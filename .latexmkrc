# latexmk configuration — keeps the project root free of .aux/.log clutter.
$pdf_mode = 1;                 # pdflatex
$out_dir  = 'build';
$aux_dir  = 'build';

$pdflatex = 'pdflatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';

# Chapters are \include'd from chapters/, so latexmk must find them.
$ENV{'TEXINPUTS'} = './/:' . ($ENV{'TEXINPUTS'} // '');

# \include{chapters/foo} makes pdflatex write build/chapters/foo.aux, and
# pdflatex will not create that subdirectory itself. Mirror the source tree.
use File::Path qw(make_path);
make_path("$out_dir/$_") for ('chapters', 'frontmatter', 'preamble');

# Extra files to remove on `latexmk -C`.
$clean_ext = 'synctex.gz run.xml bbl fls fdb_latexmk aux.bak';
