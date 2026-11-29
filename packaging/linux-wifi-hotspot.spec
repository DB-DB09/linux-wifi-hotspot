Name:           linux-wifi-hotspot
Version:        5.0.0
Release:        1.local
Summary:        Create a WiFi hotspot (GUI + create_ap) with openSUSE fixes
License:        BSD-2-Clause
URL:            https://github.com/lakinduakash/linux-wifi-hotspot
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  glib2-devel

Requires:       hostapd
Requires:       iw
Requires:       dnsmasq
Requires:       iptables
Requires:       iproute2
Requires:       procps
Requires:       util-linux
Requires:       which
Requires:       polkit
Recommends:     haveged

%description
GUI (wihotspot-gui) and create_ap script for sharing an internet connection
over WiFi. Local build including fixes for openSUSE:
 - WiFi interface list works when iw lives in /usr/sbin
 - 802.11ax is skipped when hostapd is built without it

%prep
%autosetup

%build
%make_build

%install
%make_install

%files
%license LICENSE
%doc README.md
%{_bindir}/create_ap
%{_bindir}/wihotspot
%{_bindir}/wihotspot-gui
%config(noreplace) %{_sysconfdir}/create_ap.conf
%{_prefix}/lib/systemd/system/create_ap.service
%{_datadir}/bash-completion/completions/create_ap
%{_datadir}/doc/create_ap/
%{_datadir}/applications/wihotspot.desktop
%{_datadir}/pixmaps/wihotspot.png
%{_datadir}/icons/hicolor/*/apps/wihotspot.*
%{_datadir}/polkit-1/rules.d/90-org.opensuse.policykit.wihotspot.rules
%{_datadir}/polkit-1/actions/org.opensuse.policykit.wihotspot.policy

%changelog
* Sun Nov 29 2026 Local Build - 5.0.0-1.local
- Find iw in /usr/sbin for the WiFi interface list (openSUSE)
- Skip ieee80211ax when hostapd lacks 802.11ax support (openSUSE)
