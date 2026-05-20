Summary:	Lua utility libraries loosely based on the Python standard libraries
Summary(pl.UTF-8):	Biblioteki narzędziowe Lua wzorowane na bibliotece standardowej Pythona
Name:		lua-penlight
Version:	1.15.0
Release:	1
License:	MIT
Group:		Development/Languages
Source0:	https://github.com/lunarmodules/Penlight/archive/%{version}/Penlight-%{version}.tar.gz
# Source0-md5:	d4fac1bb40cde024213e69abcd437447
URL:		https://lunarmodules.github.io/Penlight/
Requires:	lua51
Requires:	lua51-filesystem
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Penlight is a set of pure Lua libraries focusing on input data
handling (such as reading configuration files), functional programming
(such as map, reduce, placeholder expressions, etc.), and OS path
management. Much of the functionality is inspired by the Python
standard libraries.

%description -l pl.UTF-8
Penlight to zbiór bibliotek napisanych w czystym Lua, skupiających się
na obsłudze danych wejściowych (np. czytaniu plików konfiguracyjnych),
programowaniu funkcyjnym (map, reduce, wyrażenia z zastępnikami itp.)
oraz zarządzaniu ścieżkami systemowymi. Wiele funkcji jest wzorowanych
na bibliotece standardowej Pythona.

%prep
%setup -q -n Penlight-%{version}

%build

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_datadir}/lua/5.1/pl
cp -p lua/pl/*.lua $RPM_BUILD_ROOT%{_datadir}/lua/5.1/pl/

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md README.md LICENSE.md docs
%dir %{_datadir}/lua/5.1/pl
%{_datadir}/lua/5.1/pl/*.lua
