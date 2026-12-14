#!/usr/bin/env python3
"""
7COM2008 Task 1 - Mininet-WiFi two-AP mobility experiment.
Run in a Mininet-WiFi environment with sudo:
    sudo -E python3 Task1_MininetWiFi.py
"""
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.link import wmediumd
from mn_wifi.wmediumdConnector import interference
from mn_wifi.cli import CLI
from mininet.node import Controller

UDP_PORT = 5605  # Your assigned UDP port

def topology():
    net = Mininet_wifi(accessPoint=OVSKernelAP, link=wmediumd,
                       wmediumd_mode=interference)

    info("*** Adding controller and nodes\n")
    c0 = net.addController('c0', controller=Controller)
    ap1 = net.addAccessPoint('ap1', ssid='7COM2008-WIFI',
        mode='g', channel='6', failMode='standalone',
        encrypt='wpa2', passwd='studentID',
        position='10,50,0', range=50)
    ap2 = net.addAccessPoint('ap2', ssid='7COM2008-WIFI',
        mode='g', channel='6', failMode='standalone',
        encrypt='wpa2', passwd='studentID',
        position='90,50,0', range=50)

    # Omit initial position here so mobility controls sta1's coordinates
    sta1 = net.addStation('sta1', ip='10.0.0.10/24',
        mac='02:00:00:00:00:10',
        range=30, passwd='studentID', encrypt='wpa2')
    udp = net.addStation('udp', ip='10.0.0.20/24',
        mac='02:00:00:00:00:20', position='105,50,0',
        range=30, passwd='studentID', encrypt='wpa2')

    info("*** Configuring propagation and radio\n")
    net.setPropagationModel(model='logDistance', exp=3)
    net.configureWifiNodes()

    info("*** Physical linear AP-to-AP link\n")
    net.addLink(ap1, ap2)

    # 1. Open the graph BEFORE net.build() so the window always renders
    net.plotGraph(max_x=150, max_y=150)

    # 2. Configure mobility BEFORE net.build() so it attaches to the graph
    info("*** STA1 mobility: 10s to 20s, speed 1-5 m/s\n")
    net.startMobility(time=0, repetitions=1)
    net.mobility(sta1, 'start', time=10, position='25,50,0')
    net.mobility(sta1, 'stop', time=20, position='95,50,0')
    net.stopMobility(time=21)

    info("*** Building and starting network\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** CLI is open. Run ping and UDP tests here.\n")
    info("*** Example: sta1 ping -c 4 10.0.0.20\n")
    info(f"*** Start UDP server on udp: udp iperf -s -u -p {UDP_PORT} &\n")
    info(f"*** Start UDP client on sta1: sta1 iperf -c 10.0.0.20 -u -b 10M -t 120 -p {UDP_PORT}\n")
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
