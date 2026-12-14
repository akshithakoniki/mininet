#!/usr/bin/env python3
"""
7COM2008 Task 3 - Mininet path to a cloud-hosted static website.
Three switches in series; H1 and H2 connect to S1. S3 connects to NAT.
Run in a Mininet environment:
    sudo python3 Task3_Mininet_Cloud.py

Deploy the accompanying website folder to a GitHub repository and connect
that repository to Render as a Static Site. Replace WEBSITE_URL below with
your actual Render URL after deployment.
"""
from mininet.net import Mininet
from mininet.node import Controller
from mininet.link import TCLink
from mininet.nodelib import NAT
from mininet.cli import CLI
from mininet.log import setLogLevel, info

WEBSITE_URL = 'https://YOUR-SITE.onrender.com'

def topology():
    net = Mininet(controller=Controller, link=TCLink, autoSetMacs=True)
    c0 = net.addController('c0')
    h1 = net.addHost('h1', ip='10.0.0.1/24')
    h2 = net.addHost('h2', ip='10.0.0.2/24')
    s1 = net.addSwitch('s1')
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')
    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)
    nat = net.addNAT('nat0', connect='s3', ip='10.0.0.254/24')
    net.start()
    nat.configDefault()
    info('*** Test from H1: ping -c 4 1.1.1.1\n')
    info('*** Test website: h1 curl -I ' + WEBSITE_URL + '\n')
    info('*** Open H1 terminal: xterm h1; then run curl -L ' + WEBSITE_URL + '\n')
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
