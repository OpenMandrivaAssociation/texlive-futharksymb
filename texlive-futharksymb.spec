%global tl_name futharksymb
%global tl_revision 78514

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.2.0
Release:	%{tl_revision}.1
Summary:	Macros for entering futhark runes
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/futharksymb
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/futharksymb.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/futharksymb.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides simple macros for entering both younger- and elder
futhark runes using the allrunes package.

