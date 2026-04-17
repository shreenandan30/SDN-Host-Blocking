from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

BLOCKED_MAC = None

def _handle_ConnectionUp(event):
    log.info("Switch connected")

def _handle_PacketIn(event):
    global BLOCKED_MAC

    packet = event.parsed
    src = packet.src

    if BLOCKED_MAC is None:
        BLOCKED_MAC = str(src)
        log.warning("🚫 Marking suspicious host: %s", src)
        return

    if str(src) == BLOCKED_MAC:
        log.warning("🚫 Blocking host: %s", src)

        msg = of.ofp_flow_mod()
        msg.match.dl_src = src
        msg.priority = 100
        event.connection.send(msg)
        return

    log.info("✅ Allowed host: %s", src)

    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    event.connection.send(msg)

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("🔥 Dynamic Host Blocking Started")
