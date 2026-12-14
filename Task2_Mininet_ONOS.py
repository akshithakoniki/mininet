#!/usr/bin/env python3
"""
7COM2008 Task 2 - Seven-switch ring for six lecture rooms and server room.
Run in a Mininet environment:
    sudo python3 Task2_Mininet_ONOS.py

Configure ONOS and its OpenFlow controller address/port for your lab before
running. Replace the example assigned host/server pair and IP/MAC addresses
with the allocation list values issued for your student number.
"""
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def topology():
    net = Mininet(controller=RemoteController, switch=OVSSwitch,
                  link=TCLink, autoSetMacs=False, build=False)
    c0 = net.addController('onos', controller=RemoteController,
                           ip='127.0.0.1', port=6653)

    # One switch in each lecture room and one in the server room.
    sw = {}
    for name in ['sA','sB','sC','sD','sE','sF','sSR']:
        sw[name] = net.addSwitch(name, protocols='OpenFlow13')

    # Ring: A-B-C-D-E-F-ServerRoom-A
    ring = [('sA','sB'),('sB','sC'),('sC','sD'),('sD','sE'),
            ('sE','sF'),('sF','sSR'),('sSR','sA')]
    for a,b in ring:
        net.addLink(sw[a], sw[b], bw=100)

    hosts = [
      ('h1','10.10.0.11/16','02:00:00:00:00:11','sA'),
      ('h2','10.10.0.12/16','02:00:00:00:00:12','sB'),
      ('h3','10.10.0.13/16','02:00:00:00:00:13','sC'),
      ('h4','10.10.0.14/16','02:00:00:00:00:14','sD'),
      ('h5','10.10.0.15/16','02:00:00:00:00:15','sE'),
      ('h6','10.10.0.16/16','02:00:00:00:00:16','sF'),
      ('server1','10.10.0.101/16','02:00:00:00:01:01','sSR'),
      ('server2','10.10.0.102/16','02:00:00:00:01:02','sSR'),
    ]
    for name, ip, mac, switch in hosts:
        host = net.addHost(name, ip=ip, mac=mac)
        net.addLink(host, sw[switch], bw=100)

    net.build()
    c0.start()
    for s in sw.values():
        s.start([c0])

    info("*** Task 2 ring topology started. Verify ONOS GUI and flows.\n")
    info("*** Example connectivity: h1 ping -c 4 server1\n")
    info("*** Run TCP server on allocated server: iperf -s -p YOUR_PORT\n")
    info("*** Run TCP client on allocated host: iperf -c SERVER_IP -t 120 -i 1 -p YOUR_PORT\n")
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
