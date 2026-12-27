<div align="center">

# Awesome VPN [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Open-source VPN tools you can actually use: one-command WireGuard servers, mesh networks, clients, ways around censorship, and libraries for building your own.

[![Links](https://github.com/dutchakdev/awesome-vpn/actions/workflows/links.yml/badge.svg)](https://github.com/dutchakdev/awesome-vpn/actions/workflows/links.yml)
[![Lint](https://github.com/dutchakdev/awesome-vpn/actions/workflows/lint.yml/badge.svg)](https://github.com/dutchakdev/awesome-vpn/actions/workflows/lint.yml)
[![Last commit](https://img.shields.io/github/last-commit/dutchakdev/awesome-vpn)](https://github.com/dutchakdev/awesome-vpn/commits/main)
[![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-blue)](LICENSE)

[![Stand With Ukraine](https://raw.githubusercontent.com/vshymanskyy/StandWithUkraine/main/banner2-direct.svg)](https://vshymanskyy.github.io/StandWithUkraine/)

**[Servers](#self-hosted-servers)** ·
**[Web UIs](#web-uis-and-management)** ·
**[Mesh](#mesh-and-overlay-networks)** ·
**[P2P Tunnels](#peer-to-peer-tunnels)** ·
**[Zero Trust](#zero-trust-access)** ·
**[Clients](#clients)** ·
**[Anti-censorship](#censorship-circumvention)** ·
**[Libraries](#libraries)** ·
**[Reading](#articles-and-guides)**

</div>

Every project here is open source and still alive. Dead ones get removed in regular reviews, see [Contributing](#contributing) for the rules.

## Contents

- [Where to Start](#where-to-start)
- [Protocols and Specifications](#protocols-and-specifications)
- [Self-Hosted Servers](#self-hosted-servers)
  - [Server Software](#server-software)
  - [Installers and Scripts](#installers-and-scripts)
- [Web UIs and Management](#web-uis-and-management)
- [Mesh and Overlay Networks](#mesh-and-overlay-networks)
- [Peer-to-Peer Tunnels](#peer-to-peer-tunnels)
- [Tailnet Add-ons](#tailnet-add-ons)
- [Zero Trust Access](#zero-trust-access)
- [Clients](#clients)
  - [Desktop and Cross-Platform](#desktop-and-cross-platform)
  - [Mobile](#mobile)
  - [Containers and Per-App Routing](#containers-and-per-app-routing)
  - [Open-Source Provider Apps](#open-source-provider-apps)
- [Censorship Circumvention](#censorship-circumvention)
  - [Protocols and Cores](#protocols-and-cores)
  - [Obfuscation and Transport Wrappers](#obfuscation-and-transport-wrappers)
  - [DNS Tunnels](#dns-tunnels)
  - [DPI Bypass](#dpi-bypass)
  - [Ready-to-Use Tools](#ready-to-use-tools)
  - [Proxy Clients](#proxy-clients)
  - [Server Panels](#server-panels)
- [Decentralized VPN](#decentralized-vpn)
- [Tunneling and Port Exposure](#tunneling-and-port-exposure)
- [Proxy Tools](#proxy-tools)
- [Kubernetes and Cloud](#kubernetes-and-cloud)
- [Kernel Modules and Drivers](#kernel-modules-and-drivers)
- [Libraries](#libraries)
  - [Go](#go)
  - [Rust](#rust)
  - [C and C++](#c-and-c)
  - [Python](#python)
  - [Java and Kotlin](#java-and-kotlin)
  - [Swift](#swift)
  - [Other Languages](#other-languages)
- [Security Research](#security-research)
- [Testing and Measurement](#testing-and-measurement)
- [Articles and Guides](#articles-and-guides)
  - [Getting Started](#getting-started)
  - [Under the Hood](#under-the-hood)
  - [Infrastructure and Teams](#infrastructure-and-teams)
  - [Protocol Design and the Future](#protocol-design-and-the-future)
- [Communities](#communities)
- [Related Lists](#related-lists)
- [Contributing](#contributing)

## Where to Start

| I want to… | Start with |
| --- | --- |
| Run a personal VPN on a VPS in minutes | [wg-easy](#web-uis-and-management), [Algo VPN](#installers-and-scripts), [wireguard-install](#installers-and-scripts) |
| Connect my laptops, servers and phones into one private network | [NetBird](#mesh-and-overlay-networks), [Headscale](#mesh-and-overlay-networks), [Nebula](#mesh-and-overlay-networks) |
| Connect two machines once, with no accounts or setup | [Tailcat](#peer-to-peer-tunnels), [dumbpipe](#peer-to-peer-tunnels), [Holesail](#peer-to-peer-tunnels) |
| Give a team access to internal apps without a classic VPN | [Pangolin](#zero-trust-access), [Defguard](#zero-trust-access), [OpenZiti](#zero-trust-access) |
| Get online where VPNs are blocked | [Amnezia VPN](#desktop-and-cross-platform), [Outline](#server-software), [Xray-core](#protocols-and-cores) |
| Route only one app or container through a VPN | [Gluetun](#containers-and-per-app-routing), [vopono](#containers-and-per-app-routing), [wireproxy](#containers-and-per-app-routing) |
| Expose a local service to the internet | [frp](#tunneling-and-port-exposure), [zrok](#tunneling-and-port-exposure), [rathole](#tunneling-and-port-exposure) |
| Build my own VPN product | [Libraries](#libraries) |

```mermaid
flowchart LR
    A{What do you need?} -->|Private network between your devices| M[Mesh: NetBird, Headscale, Nebula]
    A -->|Quick link between two machines| P[P2P tunnel: Tailcat, dumbpipe]
    A -->|One exit server for privacy| S[Self-hosted: wg-easy, Algo]
    A -->|Access to internal apps| Z[Zero Trust: Pangolin, OpenZiti]
    A -->|Bypass blocking| C[Obfuscated: AmneziaWG, Xray, Outline]
    S -->|Blocked by DPI?| C
```

## Protocols and Specifications

- [IKEv2 (RFC 7296)](https://www.rfc-editor.org/rfc/rfc7296) - Internet Key Exchange, the key agreement protocol behind modern IPsec VPNs.
- [MASQUE](https://datatracker.ietf.org/wg/masque/about/) - IETF working group for proxying IP and UDP over HTTP/3. See [RFC 9298 (CONNECT-UDP)](https://www.rfc-editor.org/rfc/rfc9298) and [RFC 9484 (CONNECT-IP)](https://www.rfc-editor.org/rfc/rfc9484).
- [Noise Protocol Framework](http://www.noiseprotocol.org/) - Framework for crypto handshakes, used by WireGuard, Nebula and others.
- [OpenVPN Protocol](https://openvpn.net/community-docs/openvpn-protocol/) - Description of the OpenVPN control and data channels.
- [Rosenpass](https://rosenpass.eu/whitepaper.pdf) - Formally verified post-quantum key exchange that feeds a pre-shared key into WireGuard.
- [WireGuard Protocol](https://www.wireguard.com/protocol/) - Protocol and cryptography overview, with the [whitepaper](https://www.wireguard.com/papers/wireguard.pdf) and [formal verification](https://www.wireguard.com/formal-verification/) work.

**[⬆ back to top](#contents)**

## Self-Hosted Servers

### Server Software

- [accel-ppp](https://github.com/accel-ppp/accel-ppp) - High-performance PPTP, L2TP, SSTP, PPPoE and IPoE server for Linux.
- [Easy-RSA](https://github.com/OpenVPN/easy-rsa) - Shell-based CA tool for issuing OpenVPN and IPsec certificates.
- [Libreswan](https://github.com/libreswan/libreswan) - IPsec implementation for Linux with IKEv1 and IKEv2 support.
- [ocserv](https://gitlab.com/openconnect/ocserv) - OpenConnect server, compatible with Cisco AnyConnect clients.
- [OpenVPN](https://github.com/OpenVPN/openvpn) - TLS-based VPN daemon that works almost everywhere.
- [Outline Server](https://github.com/OutlineFoundation/outline-server) - Shadowsocks-based server built for access in censored networks.
- [Pritunl](https://github.com/pritunl/pritunl) - Distributed OpenVPN and WireGuard server with a web console.
- [SoftEther VPN](https://github.com/SoftEtherVPN/SoftEtherVPN) - Multi-protocol server: SSL-VPN, L2TP/IPsec, OpenVPN and SSTP.
- [strongSwan](https://github.com/strongswan/strongswan) - IPsec/IKEv2 suite for Linux, BSD, macOS and Android.

### Installers and Scripts

- [Algo VPN](https://github.com/trailofbits/algo) - Ansible scripts that deploy a personal WireGuard and IPsec server in the cloud.
- [docker-ipsec-vpn-server](https://github.com/hwdsl2/docker-ipsec-vpn-server) - Docker image with IPsec/L2TP, Cisco IPsec and IKEv2.
- [docker-wireguard](https://github.com/linuxserver/docker-wireguard) - LinuxServer.io WireGuard image for server and client mode.
- [Mistborn](https://gitlab.com/cyber5k/mistborn) - Self-hosted platform that bundles WireGuard with ad blocking and other services.
- [openvpn-install (angristan)](https://github.com/angristan/openvpn-install) - Script for a secure OpenVPN server on most Linux distributions.
- [openvpn-install (Nyr)](https://github.com/Nyr/openvpn-install) - OpenVPN road warrior installer.
- [PiVPN](https://github.com/pivpn/pivpn) - WireGuard or OpenVPN installer for Raspberry Pi and Debian. Maintained on a best-effort basis.
- [setup-ipsec-vpn](https://github.com/hwdsl2/setup-ipsec-vpn) - Scripts for IPsec/L2TP, Cisco IPsec and IKEv2 servers.
- [WireGuard Install (hwdsl2)](https://github.com/hwdsl2/wireguard-install) - WireGuard installer from the author of setup-ipsec-vpn.
- [wireguard-install (angristan)](https://github.com/angristan/wireguard-install) - WireGuard installer for Linux servers.
- [wireguard-install (Nyr)](https://github.com/Nyr/wireguard-install) - WireGuard road warrior installer.
- [WireHole](https://github.com/IAmStoxe/wirehole) - Docker Compose stack with WireGuard, Pi-hole and Unbound.

**[⬆ back to top](#contents)**

## Web UIs and Management

- [Headplane](https://github.com/tale/headplane) - Feature-complete web UI for Headscale.
- [headscale-ui](https://github.com/gurucomputing/headscale-ui) - Lightweight web front end for Headscale.
- [OpenVPN UI](https://github.com/d3vilh/openvpn-ui) - Web interface for OpenVPN servers and clients.
- [ovpn-admin](https://github.com/palark/ovpn-admin) - Web UI for managing OpenVPN users and certificates.
- [WG Portal](https://github.com/h44z/wg-portal) - WireGuard configuration portal with LDAP and OAuth login.
- [wg-access-server](https://github.com/freifunkMUC/wg-access-server) - WireGuard server with a web UI, SSO and per-user devices.
- [wg-easy](https://github.com/wg-easy/wg-easy) - WireGuard server and admin UI in a single container.
- [WGDashboard](https://github.com/WGDashboard/WGDashboard) - Dashboard for WireGuard and AmneziaWG servers.
- [wgrest](https://github.com/suquant/wgrest) - REST API for managing WireGuard peers.
- [WgServerforWindows](https://github.com/micahmo/WgServerforWindows) - Desktop app that runs and manages a WireGuard server on Windows.
- [Wiregate](https://github.com/NOXCIS/Wiregate) - WireGuard and AmneziaWG server with web UI, Tor and DNS filtering.
- [wireguard_webadmin](https://github.com/eduardogsilva/wireguard_webadmin) - Web interface for WireGuard with firewall and routing rules.

**[⬆ back to top](#contents)**

## Mesh and Overlay Networks

- [cjdns](https://github.com/cjdelisle/cjdns) - Encrypted IPv6 network where addresses come from public keys.
- [cunicu](https://codeberg.org/cunicu/cunicu) - Zero-configuration mesh VPN over WireGuard with ICE-based NAT traversal.
- [EasyTier](https://github.com/EasyTier/EasyTier) - Decentralized mesh VPN in Rust with WireGuard support.
- [Headscale](https://github.com/juanfont/headscale) - Self-hosted implementation of the Tailscale control server.
- [Husarnet](https://github.com/husarnet/husarnet) - Peer-to-peer VPN for robots, IoT and microcontrollers.
- [Hyprspace](https://github.com/hyprspace/hyprspace) - Lightweight VPN on top of libp2p.
- [innernet](https://github.com/tonarino/innernet) - Private network system with CIDR-based groups on top of WireGuard.
- [n2n](https://github.com/ntop/n2n) - Layer 2 peer-to-peer VPN.
- [Nebula](https://github.com/slackhq/nebula) - Overlay network from Slack with certificate-based identity.
- [NetBird](https://github.com/netbirdio/netbird) - WireGuard mesh with SSO, access policies and a self-hostable control plane.
- [Netmaker](https://github.com/gravitl/netmaker) - Platform for WireGuard networks across clouds, sites and devices.
- [Rayfish](https://github.com/rayfish/rayfish) - Peer-to-peer mesh VPN over iroh with DHT discovery, identity-based IPv6 addresses and Magic DNS, with no control server.
- [Tailscale](https://github.com/tailscale/tailscale) - Mesh VPN client and daemon built on WireGuard.
- [tinc](https://github.com/gsliepen/tinc) - Mesh VPN daemon that has been around since 1998.
- [Tunnet](https://github.com/tunnetio/Tunnet) - Mesh networking where the control plane, relays and dashboard are all open and self-hostable.
- [Yggdrasil](https://github.com/yggdrasil-network/yggdrasil-go) - Encrypted IPv6 overlay with scalable routing.
- [ZeroTier](https://github.com/zerotier/ZeroTierOne) - Virtual Ethernet switch across the internet.

**[⬆ back to top](#contents)**

## Peer-to-Peer Tunnels

One-off encrypted links between two machines: no accounts, no control plane, no port forwarding. One side gets an address or ticket, the other side dials it.

- [dumbpipe](https://github.com/n0-computer/dumbpipe) - Unix pipes and TCP port forwarding between devices over iroh, dialed by a ticket.
- [Global Socket](https://github.com/hackerschoice/gsocket) - Connects two machines behind NAT or firewalls through a relay, using only a shared secret.
- [gonc](https://github.com/threatexpert/gonc) - Netcat with automatic NAT traversal and encrypted P2P links.
- [Holesail](https://github.com/holesail/holesail) - Tunnels any port over Hyperswarm, connect with a key or QR code.
- [pai-sho](https://github.com/cablehead/pai-sho) - Forwards ports between your own machines over iroh, with access granted per peer key.
- [sendme](https://github.com/n0-computer/sendme) - Sends files and directories directly between machines over iroh.
- [Tailcat](https://github.com/tailscale/tailcat) - Netcat over Tailscale's data plane (WireGuard, NAT traversal, DERP relays) without an account or control plane. Has an in-browser [demo](https://tailscale.github.io/tailcat/).

**[⬆ back to top](#contents)**

## Tailnet Add-ons

Small services that run on a Tailscale or Headscale network and use it for identity and access control.

- [caddy-tailscale](https://github.com/tailscale/caddy-tailscale) - Caddy plugin that serves sites directly on a tailnet. Experimental.
- [golink](https://github.com/tailscale/golink) - Private `go/` shortlink service for a tailnet.
- [ScaleTail](https://github.com/tailscale-dev/ScaleTail) - Docker Compose stacks for 120+ self-hosted apps, each with a Tailscale sidecar.
- [setec](https://github.com/tailscale/setec) - Secrets management service that uses the tailnet for access control.
- [Tailscale GitHub Action](https://github.com/tailscale/github-action) - Connects CI jobs to a tailnet.
- [tclip](https://github.com/tailscale-dev/tclip) - Pastebin for tailnet users.
- [tsidp](https://github.com/tailscale/tsidp) - OIDC/OAuth identity provider that logs users in by their tailnet identity.
- [tsnsrv](https://github.com/boinkor-net/tsnsrv) - Reverse proxy that puts each service on the tailnet as its own node.

**[⬆ back to top](#contents)**

## Zero Trust Access

- [Cloudflare Tunnel](https://github.com/cloudflare/cloudflared) - Client for publishing services through Cloudflare without opening ports.
- [Defguard](https://github.com/DefGuard/defguard) - WireGuard access management with real MFA on connect.
- [Firezone](https://github.com/firezone/firezone) - Zero trust remote access with a Rust WireGuard data plane.
- [oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) - Reverse proxy that adds OAuth2/OIDC login in front of any app.
- [Octelium](https://github.com/octelium/octelium) - Self-hosted zero trust platform that works as a VPN, ZTNA or API gateway.
- [OpenZiti](https://github.com/openziti/ziti) - Zero trust overlay network with SDKs for embedding into apps.
- [Pangolin](https://github.com/fosrl/pangolin) - Tunneled reverse proxy and VPN replacement built on WireGuard.
- [Pomerium](https://github.com/pomerium/pomerium) - Identity-aware access proxy.
- [Pritunl Zero](https://github.com/pritunl/pritunl-zero) - Zero trust access to web services and SSH.
- [Teleport](https://github.com/gravitational/teleport) - Identity-based access to SSH, Kubernetes, databases and web apps.
- [Warpgate](https://github.com/warp-tech/warpgate) - Transparent bastion for SSH, HTTPS, Kubernetes, databases and RDP.

**[⬆ back to top](#contents)**

## Clients

### Desktop and Cross-Platform

- [Amnezia VPN](https://github.com/amnezia-vpn/amnezia-client) - Client that also deploys its own server to your VPS, with AmneziaWG, Xray and OpenVPN.
- [OpenConnect](https://gitlab.com/openconnect/openconnect) - Client for Cisco AnyConnect, Pulse, GlobalProtect and Fortinet VPNs. [GUI](https://gitlab.com/openconnect/openconnect-gui) available.
- [OpenVPN 3 Linux](https://github.com/OpenVPN/openvpn3-linux) - Modern OpenVPN client for Linux, built on D-Bus.
- [OpenVPN GUI](https://github.com/OpenVPN/openvpn-gui) - Windows front end for OpenVPN.
- [Outline Client](https://github.com/OutlineFoundation/outline-apps) - Client and manager apps for Outline servers.
- [Passepartout](https://github.com/partout-io/passepartout) - OpenVPN and WireGuard client for Apple platforms and Android.
- [Pritunl Client](https://github.com/pritunl/pritunl-client) - OpenVPN and WireGuard client for Pritunl servers.
- [Tunnelblick](https://github.com/Tunnelblick/Tunnelblick) - OpenVPN client for macOS.
- [vortix](https://github.com/Harry-kp/vortix) - Terminal UI for WireGuard and OpenVPN tunnels.
- [WireGuard](https://www.wireguard.com/install/) - Official apps for Windows, macOS, iOS, Android and Linux.

### Mobile

- [Rethink](https://github.com/celzero/rethink-app) - Android firewall and DNS client that can route apps through WireGuard.
- [WG Tunnel](https://github.com/wgtunnel/android) - WireGuard and AmneziaWG client for Android with auto-tunneling by Wi-Fi.
- [WireGuard for Android](https://github.com/WireGuard/wireguard-android) - Official Android app.

### Containers and Per-App Routing

- [Gluetun](https://github.com/passteque/gluetun) - Thin Docker container that routes other containers through many VPN providers.
- [vopono](https://github.com/jamesmcm/vopono) - Runs single applications through VPN tunnels in network namespaces.
- [wireproxy](https://github.com/windtf/wireproxy) - WireGuard client exposed as a SOCKS5/HTTP proxy.

### Open-Source Provider Apps

Apps from commercial or non-profit VPN services that publish their source code.

- [Bitmask](https://github.com/leapcode/bitmask-vpn) - Desktop client by LEAP, used by Riseup VPN and Calyx VPN.
- [Eddie](https://github.com/AirVPN/Eddie) - AirVPN client for OpenVPN and WireGuard.
- [IVPN](https://github.com/ivpn/desktop-app) - Desktop app, plus [Android](https://github.com/ivpn/android-app) and [iOS](https://github.com/ivpn/ios-app) apps.
- [Mozilla VPN](https://github.com/mozilla-mobile/mozilla-vpn-client) - Cross-platform client by Mozilla.
- [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) - Desktop and mobile apps, written mostly in Rust.
- [NordVPN for Linux](https://github.com/NordSecurity/nordvpn-linux) - NordVPN Linux client.
- [NymVPN](https://github.com/nymtech/nym-vpn-client) - Client with a WireGuard mode and a mixnet mode for stronger anonymity.
- [Proton VPN](https://github.com/ProtonVPN/proton-vpn-gtk-app) - Linux app, plus [Android](https://github.com/ProtonVPN/android-app) and [iOS/macOS](https://github.com/ProtonVPN/ios-mac-app) apps.
- [Windscribe](https://github.com/Windscribe/Desktop-App) - Desktop app, plus an [Android](https://github.com/Windscribe/Android-App) app.

**[⬆ back to top](#contents)**

## Censorship Circumvention

### Protocols and Cores

- [AmneziaWG](https://docs.amnezia.org/documentation/amnezia-wg/) - WireGuard fork that adds junk packets and changes headers to defeat DPI fingerprinting.
- [Hysteria](https://github.com/HyNetworks/hysteria) - QUIC-based proxy that holds up on lossy networks.
- [mihomo](https://github.com/MetaCubeX/mihomo/tree/Meta) - Rule-based proxy core, the maintained successor of Clash.
- [NaiveProxy](https://github.com/klzgrad/naiveproxy) - Uses Chromium's network stack so traffic looks like a regular browser.
- [REALITY](https://github.com/XTLS/REALITY) - TLS camouflage that borrows the handshake of a real website.
- [Shadowsocks](https://github.com/shadowsocks/shadowsocks-rust) - Encrypted SOCKS5 proxy, Rust implementation.
- [sing-box](https://github.com/SagerNet/sing-box) - Universal proxy platform that supports most modern protocols.
- [TrustTunnel](https://github.com/TrustTunnel/TrustTunnel) - AdGuard's VPN protocol that mimics HTTP/2 and HTTP/3 traffic.
- [V2Ray](https://github.com/v2fly/v2ray-core) - Platform for building proxies, home of VMess.
- [Xray-core](https://github.com/XTLS/Xray-core) - V2Ray fork with VLESS, XTLS and REALITY.

### Obfuscation and Transport Wrappers

- [Cloak](https://github.com/cbeuw/Cloak) - Pluggable transport that makes proxy traffic look like a TLS website.
- [lyrebird](https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/lyrebird) - Tor's obfs4, meek and WebTunnel pluggable transports.
- [mieru](https://github.com/enfein/mieru) - SOCKS5/HTTP proxy with a protocol designed against traffic analysis.
- [Snowflake](https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/snowflake) - Pluggable transport that relays traffic through volunteer browsers over WebRTC.
- [swgp-go](https://github.com/database64128/swgp-go) - WireGuard proxy that hides the protocol with minimal overhead.
- [udp2raw](https://github.com/wangyu-/udp2raw) - Wraps UDP traffic, such as WireGuard, in fake TCP or ICMP.
- [wstunnel](https://github.com/erebe/wstunnel) - Tunnels any traffic over WebSocket or HTTP/2.

### DNS Tunnels

Last-resort transports for networks where only DNS gets through.

- [dnstt](https://www.bamsoftware.com/software/dnstt/) - DNS tunnel over DoH and DoT, with Noise encryption and KCP reliability.
- [MasterDnsVPN](https://github.com/masterking32/MasterDnsVPN) - DNS tunneling VPN tuned for heavy censorship.
- [slipstream](https://github.com/EndPositive/slipstream) - Multi-path covert channel over DNS, built on QUIC.

### DPI Bypass

Local tools that alter packets so DPI cannot classify them. No remote server needed.

- [B4](https://github.com/DanielLavrushin/b4) - Packet processor with a web UI for bypassing DPI on Linux and routers.
- [ByeByeDPI](https://github.com/romanvht/ByeByeDPI) - Android app that runs ByeDPI locally.
- [ByeDPI](https://github.com/hufrea/byedpi) - Local SOCKS proxy that splits and disguises packets.
- [GoodbyeDPI](https://github.com/ValdikSS/GoodbyeDPI) - DPI circumvention utility for Windows.
- [SpoofDPI](https://github.com/xvzc/spoofdpi) - Simple DPI bypass tool in Go.
- [zapret](https://github.com/bol-van/zapret) - Multi-platform DPI bypass for Linux, routers, Windows and macOS.

### Ready-to-Use Tools

- [Aether Next](https://github.com/deathline94/aether-next) - Windows and Android app for the [Aether](https://github.com/CluvexStudio/Aether) MASQUE/WARP core, with WireGuard, Tor and Psiphon carriers and anti-DPI obfuscation. No server or account needed.
- [Caspian-BYOC](https://github.com/Iman/caspian) - Turns a PC, Mac or Raspberry Pi into a Wi-Fi hotspot that sends every connected device through your Xray tunnel.
- [Geph](https://github.com/geph-official/geph5) - Censorship-resistant VPN with a free tier.
- [Lantern](https://github.com/getlantern/lantern) - Censorship-circumvention app for all major platforms.
- [Outline SDK](https://github.com/OutlineFoundation/outline-sdk) - Go SDK for building tools that resist network interference.
- [Psiphon](https://github.com/Psiphon-Labs/psiphon-tunnel-core) - Circumvention system with automatic transport selection.
- [Tor](https://gitlab.torproject.org/tpo/core/tor) - Onion routing network for anonymity. Combine with pluggable transports in blocked regions.
- [usque](https://github.com/Diniboy1123/usque) - Open reimplementation of the Cloudflare WARP client using MASQUE.

### Proxy Clients

- [Carbon](https://github.com/sinamp00/Carbon) - Android client for censorship circumvention with built-in MASQUE and WireGuard connection options, custom server imports and per-app routing.
- [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) - Desktop GUI for mihomo, built with Tauri.
- [Cyber6](https://github.com/6ixbidev/Cyber6-Android) - Android client for Xray, WireGuard/AmneziaWG and MASQUE with endpoint scanning and per-app routing. A [Windows](https://github.com/6ixbidev/Cyber6-Windows) version is also available.
- [Hiddify](https://github.com/hiddify/hiddify-app) - Multi-platform client for sing-box, Xray, Hysteria and TUIC configs.
- [Throne](https://github.com/throneproj/Throne) - Cross-platform GUI on top of sing-box, formerly NekoRay.
- [v2rayN](https://github.com/2dust/v2rayN) - GUI client for Windows, Linux and macOS for Xray and sing-box.
- [v2rayNG](https://github.com/2dust/v2rayNG) - Android client for Xray and V2Ray.
- [Veloce](https://github.com/frank-vpl/Veloce) - Android client powered by the Hiddify and Aether cores, with Cloudflare WARP profiles and region routing. A [desktop version](https://github.com/frank-vpl/Veloce-Desktop) for Windows, Linux and macOS is also available.

### Server Panels

- [3x-ui](https://github.com/MHSanaei/3x-ui) - Multi-user web panel for Xray.
- [Hiddify Manager](https://github.com/hiddify/Hiddify-Manager) - Multi-user anti-censorship panel with simple install.
- [PasarGuard](https://github.com/PasarGuard/panel) - Xray management panel, a continuation of Marzban.
- [Remnawave](https://github.com/remnawave/panel) - Proxy management panel built on Xray-core.
- [S-UI](https://github.com/alireza0/s-ui) - Web panel for sing-box.

**[⬆ back to top](#contents)**

## Decentralized VPN

- [MASQ](https://github.com/MASQ-Project/Node) - Mesh network node that mixes VPN and Tor ideas.
- [Mysterium Node](https://github.com/mysteriumnetwork/node) - Node software for a peer-to-peer VPN network.
- [Nym](https://github.com/nymtech/nym) - Mixnet that protects against traffic analysis by global observers.
- [URnetwork](https://github.com/urnetwork/connect) - Client and provider engine for a peer-to-peer VPN whose traffic exits through members' devices.

**[⬆ back to top](#contents)**

## Tunneling and Port Exposure

- [bore](https://github.com/ekzhang/bore) - Minimal CLI for exposing local ports through a remote server.
- [chisel](https://github.com/jpillora/chisel) - Fast TCP/UDP tunnel over HTTP, secured with SSH.
- [frp](https://github.com/fatedier/frp) - Reverse proxy for exposing servers behind NAT or a firewall.
- [Ligolo-ng](https://github.com/nicocha30/ligolo-ng) - Tunneling and pivoting tool that uses a TUN interface.
- [rathole](https://github.com/rathole-org/rathole) - Lightweight reverse proxy for NAT traversal in Rust.
- [sish](https://github.com/antoniomika/sish) - Self-hosted ngrok alternative that works with plain SSH clients.
- [sshuttle](https://github.com/sshuttle/sshuttle) - Transparent proxy over SSH that works as a poor man's VPN.
- [Wiredoor](https://github.com/wiredoor/wiredoor) - Self-hosted ingress that exposes services over WireGuard.
- [zrok](https://github.com/openziti/zrok) - Public and private sharing of services, built on OpenZiti.

**[⬆ back to top](#contents)**

## Proxy Tools

- [3proxy](https://github.com/3proxy/3proxy) - Tiny proxy server with HTTP, SOCKS and port mapping.
- [dae](https://github.com/daeuniverse/dae) - eBPF-based transparent proxy for Linux.
- [glider](https://github.com/nadoo/glider) - Forward proxy with chaining, load balancing and a DNS server.
- [GOST](https://github.com/go-gost/gost) - Tunnel and proxy toolkit with many protocols.
- [hev-socks5-tunnel](https://github.com/heiher/hev-socks5-tunnel) - Fast tun2socks for Linux, Android, iOS and macOS.
- [Privoxy](https://www.privoxy.org/) - Filtering HTTP proxy.
- [ProxyChains-NG](https://github.com/rofl0r/proxychains-ng) - Forces any program's TCP connections through proxies.
- [Squid](https://github.com/squid-cache/squid) - Caching forward proxy.
- [tinyproxy](https://github.com/tinyproxy/tinyproxy) - Light HTTP/HTTPS proxy daemon.
- [tun2socks](https://github.com/xjasonlyu/tun2socks) - Routes all traffic from a TUN device through a proxy, using the gVisor stack.

**[⬆ back to top](#contents)**

## Kubernetes and Cloud

- [Cilium WireGuard encryption](https://docs.cilium.io/en/stable/security/network/encryption-wireguard/) - Transparent pod-to-pod encryption with WireGuard.
- [Kilo](https://github.com/squat/kilo) - Multi-cloud Kubernetes network overlay on WireGuard.
- [NetBird Kubernetes Operator](https://github.com/netbirdio/kubernetes-operator) - Exposes Kubernetes services into a NetBird network.
- [Skupper](https://github.com/skupperproject/skupper) - Layer 7 network connecting services across clusters and clouds.
- [Submariner](https://github.com/submariner-io/submariner) - Connects pods and services across Kubernetes clusters.
- [Tailscale Kubernetes Operator](https://tailscale.com/docs/kubernetes-operator) - Ingress, egress and API server access through a tailnet.
- [Terraform Provider for Tailscale](https://github.com/tailscale/terraform-provider-tailscale) - Manages tailnet ACLs, keys and devices as code.
- [WireGuard Operator](https://github.com/NCCloud/wireguard-operator) - Kubernetes operator that deploys WireGuard servers.

**[⬆ back to top](#contents)**

## Kernel Modules and Drivers

- [AmneziaWG kernel module](https://github.com/amnezia-vpn/amneziawg-linux-kernel-module) - Linux kernel module for AmneziaWG.
- [ovpn](https://github.com/OpenVPN/ovpn-net-next) - OpenVPN data channel in the mainline Linux kernel. Replaces [ovpn-dco](https://github.com/OpenVPN/ovpn-dco).
- [Wintun](https://github.com/WireGuard/wintun) - Layer 3 TUN driver for Windows with a simple C API.
- [WireGuard for Linux](https://github.com/WireGuard/wireguard-linux) - In-kernel WireGuard implementation (mirror).
- [WireGuardNT](https://github.com/WireGuard/wireguard-nt) - Kernel-mode WireGuard for Windows.

**[⬆ back to top](#contents)**

## Libraries

Building blocks for writing your own VPN clients, servers and network tools.

### Go

- [amneziawg-go](https://github.com/amnezia-vpn/amneziawg-go) - Userspace AmneziaWG, a drop-in replacement for wireguard-go.
- [connect-ip-go](https://github.com/quic-go/connect-ip-go) - Proxying IP over HTTP/3 (RFC 9484) for quic-go.
- [go-libp2p](https://github.com/libp2p/go-libp2p) - Peer-to-peer networking stack with NAT traversal and hole punching.
- [govici](https://github.com/strongswan/govici) - Client for strongSwan's VICI control protocol.
- [gVisor netstack](https://github.com/gvisor/gvisor/tree/master/pkg/tcpip) - Userspace TCP/IP stack used by wireguard-go, Tailscale and tun2socks.
- [netlink](https://github.com/vishvananda/netlink) - Manages Linux interfaces, routes and addresses over netlink.
- [pion/ice](https://github.com/pion/ice) - ICE implementation for NAT traversal, used by NetBird.
- [sing-tun](https://github.com/SagerNet/sing-tun) - TUN library and transparent proxy stack from sing-box.
- [tsnet](https://pkg.go.dev/tailscale.com/tsnet) - Embeds a Tailscale node into a Go program.
- [wgctrl-go](https://github.com/WireGuard/wgctrl-go) - Configures WireGuard interfaces on Linux, BSD and Windows.
- [wireguard-go](https://github.com/WireGuard/wireguard-go) - Reference userspace WireGuard implementation, with a cross-platform [`tun`](https://github.com/WireGuard/wireguard-go/tree/master/tun) package.

### Rust

- [BoringTun](https://github.com/cloudflare/boringtun) - Cloudflare's userspace WireGuard implementation.
- [defguard wireguard-rs](https://github.com/DefGuard/wireguard-rs) - One API over kernel and userspace WireGuard on Linux, macOS, Windows and BSD.
- [GotaTun](https://github.com/mullvad/gotatun) - Mullvad's BoringTun fork with DAITA and multihop support, replacing wireguard-go in their apps.
- [ipstack](https://github.com/narrowlink/ipstack) - Asynchronous userspace TCP/IP stack for TUN devices.
- [iroh](https://github.com/n0-computer/iroh) - Dial peers by public key instead of IP: QUIC with NAT traversal and relay fallback.
- [leaf](https://github.com/eycorsican/leaf) - Proxy framework with TUN support and many protocols.
- [libtelio](https://github.com/NordSecurity/libtelio) - NordVPN library for VPN and meshnet features.
- [Lightway](https://github.com/expressvpn/lightway) - ExpressVPN's VPN protocol in Rust.
- [NepTUN](https://github.com/NordSecurity/NepTUN) - NordSecurity's userspace WireGuard fork of BoringTun.
- [quiche](https://github.com/cloudflare/quiche) - QUIC and HTTP/3 implementation, the base for MASQUE tunnels.
- [Rosenpass](https://github.com/rosenpass/rosenpass) - Post-quantum key exchange daemon and library for WireGuard.
- [smoltcp](https://github.com/smoltcp-rs/smoltcp) - Standalone event-driven TCP/IP stack.
- [tailscale-rs](https://github.com/tailscale/tailscale-rs) - Rust implementation of Tailscale for embedding in apps. Preview.
- [tun-rs](https://github.com/tun-rs/tun-rs) - Cross-platform TUN/TAP with sync and async APIs.
- [wireguard-control](https://github.com/tonarino/innernet/tree/main/wireguard-control) - Rust API for configuring WireGuard interfaces, from innernet.

### C and C++

- [embeddable-wg-library](https://github.com/WireGuard/wireguard-tools/tree/master/contrib/embeddable-wg-library) - Single-file C library for configuring WireGuard on Linux.
- [Lightway Core](https://github.com/expressvpn/lightway-core) - C implementation of ExpressVPN's Lightway protocol.
- [lwIP](https://github.com/lwip-tcpip/lwip) - Small TCP/IP stack for embedded systems and tun2socks tools.
- [OpenVPN 3](https://github.com/OpenVPN/openvpn3) - C++ library behind OpenVPN Connect and other OpenVPN 3 clients.

### Python

- [proton-vpn-api-core](https://github.com/ProtonVPN/python-proton-vpn-api-core) - Core library of the Proton VPN Linux app.
- [pyroute2](https://github.com/svinota/pyroute2) - Netlink library with WireGuard, routes and network namespaces.
- [python-pytun](https://github.com/montag451/pytun) - Linux TUN/TAP wrapper.
- [python-tailscale](https://github.com/frenck/python-tailscale) - Asynchronous client for the Tailscale API.
- [vici](https://pypi.org/project/vici/) - Official Python bindings for strongSwan's VICI protocol.
- [wgconfig](https://github.com/towalink/wgconfig) - Reads and writes WireGuard config files while keeping comments.
- [wireguard-tools](https://github.com/cmusatyalab/wireguard-tools) - Pure Python reimplementation of `wg`.

### Java and Kotlin

- [AmneziaWG Android](https://github.com/amnezia-vpn/amneziawg-android) - AmneziaWG tunnel library and client app for Android.
- [ics-openvpn](https://github.com/schwabe/ics-openvpn) - OpenVPN for Android. Works as an app and as a library embedded by other clients.
- [WireGuard tunnel library](https://github.com/WireGuard/wireguard-android/tree/master/tunnel) - Official `com.wireguard.android:tunnel` package for Android apps.

### Swift

- [AmneziaWG Apple](https://github.com/amnezia-vpn/amneziawg-apple) - AmneziaWG fork of WireGuardKit.
- [Partout](https://github.com/partout-io/partout) - Library for building cross-platform tunnel apps, behind Passepartout.
- [WireGuardKit](https://github.com/WireGuard/wireguard-apple/tree/master/Sources/WireGuardKit) - Official WireGuard library for iOS and macOS Network Extensions.

### Other Languages

- [H.Vpn](https://github.com/HavenDV/H.Vpn) - High-level VPN library for C#/.NET.
- [VintageNet WireGuard](https://github.com/nerves-networking/vintage_net_wireguard) - WireGuard support for Elixir Nerves devices.
- [wireguardex](https://github.com/firezone/wireguardex) - Elixir library for configuring WireGuard through Rust NIFs.

**[⬆ back to top](#contents)**

## Security Research

- [How the Great Firewall Detects Fully Encrypted Traffic](https://gfw.report/publications/usenixsecurity23/en/) - USENIX Security 2023 paper on how Shadowsocks-like traffic gets detected.
- [Port Shadow](https://citizenlab.ca/vulnerabilities-in-vpns-paper-presented-at-the-privacy-enhancing-technologies-symposium-2024/) - Attack that abuses shared VPN servers to intercept or redirect other users' traffic.
- [TunnelCrack](https://tunnelcrack.mathyvanhoef.com/) - Two leak attacks against most VPN clients through local network and server IP routing.
- [TunnelVision](https://www.leviathansecurity.com/blog/tunnelvision) - DHCP option 121 attack that pulls traffic out of the tunnel (CVE-2024-3661).

**[⬆ back to top](#contents)**

## Testing and Measurement

- [BrowserLeaks WebRTC](https://browserleaks.com/webrtc) - Checks whether WebRTC exposes your real IP.
- [DNS Leak Test](https://www.dnsleaktest.com/) - Shows which DNS resolvers your queries go through.
- [IPLeak](https://ipleak.net/) - IP, DNS, WebRTC and torrent leak checks on one page.
- [Mullvad Connection Check](https://mullvad.net/en/check) - Checks for IP, DNS and WebRTC leaks.
- [OONI Probe](https://github.com/ooni/probe-cli) - Measures internet censorship, including blocking of VPN and circumvention tools.

**[⬆ back to top](#contents)**

## Articles and Guides

### Getting Started

- [Choosing the VPN That's Right for You](https://ssd.eff.org/module/choosing-vpn-thats-right-you) - EFF guide on what a VPN does and does not protect.
- [How To Set Up WireGuard on Ubuntu](https://www.digitalocean.com/community/tutorials/how-to-set-up-wireguard-on-ubuntu-22-04) - Step-by-step server and client setup by DigitalOcean.
- [Privacy Guides: VPN Services](https://www.privacyguides.org/en/vpn/) - Provider criteria and recommendations.
- [Unofficial WireGuard Documentation](https://github.com/pirate/wireguard-docs) - Setup, configuration and topology examples.
- [WireGuard Quick Start](https://www.wireguard.com/quickstart/) - Official introduction to `wg` and `wg-quick`.

### Under the Hood

- [How NAT Traversal Works](https://tailscale.com/blog/how-nat-traversal-works) - Detailed explanation of hole punching, STUN and relays.
- [How NetBird Works](https://docs.netbird.io/about-netbird/how-netbird-works) - Architecture of a WireGuard mesh with ICE and a signal server.
- [How Tailscale Works](https://tailscale.com/blog/how-tailscale-works) - Control plane versus data plane in a mesh VPN.
- [Surpassing 10Gb/s with Tailscale](https://tailscale.com/blog/more-throughput) - Performance work on userspace WireGuard on Linux.
- [Tailcat: an open-source CLI for Tailscale's WireGuard, NAT traversal and DERP](https://tailscale.com/blog/tailcat) - Why and how the data plane was split from the control plane.
- [WireGuard Endpoint Discovery and NAT Traversal using DNS-SD](https://www.jordanwhited.com/posts/wireguard-endpoint-discovery-nat-traversal/) - Building NAT traversal on plain WireGuard.

### Infrastructure and Teams

- [OpenVPN HOWTO](https://openvpn.net/community-docs/how-to/) - Classic community guide to OpenVPN server setup and PKI.
- [Primary WireGuard Topologies](https://www.procustodibus.com/blog/2020/10/wireguard-topologies/) - Point-to-point, hub-and-spoke, point-to-site and site-to-site layouts.
- [strongSwan Documentation](https://docs.strongswan.org/docs/latest/index.html) - Configuration reference and examples for IPsec gateways.
- [WireGuard on the Arch Wiki](https://wiki.archlinux.org/title/WireGuard) - Practical reference for configs, routing and troubleshooting. See also [OpenVPN](https://wiki.archlinux.org/title/OpenVPN) and [strongSwan](https://wiki.archlinux.org/title/StrongSwan).

### Protocol Design and the Future

- [Announcing GotaTun](https://mullvad.net/en/blog/announcing-gotatun-the-future-of-wireguard-at-mullvad-vpn) - Why Mullvad moved its apps from wireguard-go to a Rust implementation.
- [BoringTun, a Userspace WireGuard Implementation in Rust](https://blog.cloudflare.com/boringtun-userspace-wireguard-rust/) - Cloudflare on writing WireGuard in Rust.
- [DAITA](https://mullvad.net/en/blog/introducing-defense-against-ai-guided-traffic-analysis-daita) - Padding and cover traffic against traffic analysis.
- [Rosenpass on the Arch Wiki](https://wiki.archlinux.org/title/Rosenpass) - Adding post-quantum security to an existing WireGuard setup.
- [Zero Trust WARP: Tunneling with a MASQUE](https://blog.cloudflare.com/zero-trust-warp-with-a-masque/) - Moving a large VPN client from WireGuard to HTTP/3-based MASQUE.

**[⬆ back to top](#contents)**

## Communities

- [net4people/bbs](https://github.com/net4people/bbs/issues) - Forum for researchers and developers of censorship circumvention.
- [r/WireGuard](https://www.reddit.com/r/WireGuard/) - WireGuard subreddit.
- [WireGuard mailing list](https://lists.zx2c4.com/mailman/listinfo/wireguard) - Development list for WireGuard.

## Related Lists

- [awesome-privacy](https://github.com/pluja/awesome-privacy) - Privacy-respecting services and alternatives.
- [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) - Software you can host yourself.
- [awesome-tunneling](https://github.com/anderspitman/awesome-tunneling) - Alternatives to ngrok, Cloudflare Tunnel and Tailscale.

**[⬆ back to top](#contents)**

## Contributing

Suggestions are welcome. Read the [contribution guidelines](CONTRIBUTING.md) first: in short, open source, maintained, one entry per pull request, alphabetical order, a short neutral description ending with a period.

Found a dead or archived project? [Open an issue](https://github.com/dutchakdev/awesome-vpn/issues/new/choose) or send a pull request that removes it.

The list is dedicated to the public domain under CC0 1.0 Universal.
