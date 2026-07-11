%global tl_name xstacks
%global tl_revision 77979

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Dedicated global stacks implementations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xstacks
License:	lppl1.3c agpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xstacks.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xstacks.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package aims at solving one problem: how to preserve some values
(tokens) beyond a variable number of nested groups. Four alternative
strategies are implemented.

