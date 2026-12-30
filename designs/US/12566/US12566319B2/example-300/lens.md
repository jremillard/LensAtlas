# Miniature camera lens, 9 elements, 11.58 mm, f/2

- lens: US12566319B2/example-300
- source: US12566319B2
- example: Example 300, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.58
- f_number: 2
- half_field_deg: 41.35
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out wide-angle lenses for telephones.
It has 9 elements and 18 aspheric surfaces. The focal length is 11.58 mm at f/2, with a half field
of 41.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.296 | 0.867 | 1.603 / 60.6 | element 1, asphere |
| 3 | 8.851 | 0.832 | air | asphere |
| 4 | 10.451 | 0.487 | 1.639 / 23.5 | element 2, asphere |
| 5 | 7.509 | 0.196 | air | asphere |
| 6 | 18.342 | 0.866 | 1.535 / 56 | element 3, asphere |
| 7 | -12.989 | 0.938 | air | asphere |
| 8 | -8.478 | 0.504 | 1.671 / 19.2 | element 4, asphere |
| 9 | -14.295 | 0.162 | air | asphere |
| 10 | -8.344 | 0.558 | 1.544 / 56 | element 5, asphere |
| 11 | 25.782 | 0.088 | air | asphere |
| 12 | 17.856 | 0.736 | 1.883 / 40.8 | element 6, asphere |
| 13 | -8.41 | 0.231 | air | asphere |
| 14 | -7.598 | 0.775 | 1.68 / 18.2 | element 7, asphere |
| 15 | -8.917 | 4.857 | air | asphere |
| 16 | -6.739 | 0.724 | 1.671 / 19.2 | element 8, asphere |
| 17 | -6.912 | 0.021 | air | asphere |
| 18 | -6.815 | 0.867 | 1.639 / 23.5 | element 9, asphere |
| 19 | 99.217 | 0.3 | air | asphere |
| 20 | infinity | 0.21 | 1.513 / 63.6 | filter |
| 21 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.08 | -1.464917127631E-04 | 6.694840128092E-05 | -3.05792460018E-05 | 1.378808537622E-05 | -4.061340824653E-06 | 7.901855699461E-07 | -9.955719144918E-08 | 7.811749965182E-09 | -3.374462216065E-10 | 5.808875034576E-12 |
| 3 | 1.048 | -7.487410778533E-04 | -3.029753493504E-04 | 2.825705598623E-04 | -1.313932830822E-04 | 3.877598780794E-05 | -7.55564490246E-06 | 9.696105446063E-07 | -7.850635098885E-08 | 3.628524583109E-09 | -7.335259258014E-11 |
| 4 | 3.607 | -7.758753803672E-03 | -1.533330367925E-03 | 1.517509013649E-03 | -7.622898727087E-04 | 2.379306901542E-04 | -4.795090193154E-05 | 6.212216501897E-06 | -4.974583016042E-07 | 2.226552902599E-08 | -4.224919084087E-10 |
| 5 | 0.819 | -1.049810618076E-02 | 8.903132647522E-04 | -6.045428728636E-04 | 3.875646641528E-04 | -1.526933962633E-04 | 3.736526999822E-05 | -5.745395490127E-06 | 5.405803474417E-07 | -2.846818238925E-08 | 6.434204713348E-10 |
| 6 | 4.521 | -3.42226586167E-03 | -2.284300781135E-04 | 1.239268299633E-04 | -1.951388942645E-05 | 6.600218181268E-07 | 3.188822900118E-07 | -6.815585426525E-08 | 7.711888509083E-09 | -5.178310313994E-10 | 1.563268369708E-11 |
| 7 | -9.227 | -4.180321284551E-03 | 2.151179737787E-04 | -1.867631487902E-04 | 1.329596084452E-04 | -4.66151826794E-05 | 9.808490664581E-06 | -1.312188134223E-06 | 1.111509839305E-07 | -5.483797776825E-09 | 1.205755307597E-10 |
| 8 | -12.43 | -1.431766403524E-02 | 1.716960761717E-03 | -5.434076693503E-04 | 3.118354419421E-04 | -1.03992368715E-04 | 2.105352871009E-05 | -2.713909443516E-06 | 2.191270865276E-07 | -1.014005529152E-08 | 2.058074482641E-10 |
| 9 | 5.762 | -6.65878347622E-03 | -1.149073643967E-04 | 2.063222409555E-04 | -1.616359617246E-05 | -3.997808274146E-06 | 1.218638245914E-06 | -1.625943608436E-07 | 1.263089291584E-08 | -5.529201578214E-10 | 1.06819990504E-11 |
| 10 | -1.831 | 4.910031432287E-03 | -1.613786100984E-03 | 5.974370171849E-04 | -1.842557083928E-04 | 3.801431542404E-05 | -5.046865886543E-06 | 4.255033629101E-07 | -2.20152527676E-08 | 6.386575232473E-10 | -7.969457266255E-12 |
| 11 | 31.513 | -1.010722700238E-02 | 6.848873580096E-04 | -1.399592207484E-05 | 5.095797810373E-06 | -3.678660497525E-06 | 7.95936612775E-07 | -8.641918289857E-08 | 5.066163821877E-09 | -1.491627936307E-10 | 1.640284009593E-12 |
| 12 | 5.847 | -5.196140335928E-03 | 4.806875636386E-04 | -1.504090205599E-04 | 3.476893609531E-05 | -6.052277000355E-06 | 7.620503751191E-07 | -6.712471428519E-08 | 3.859749549011E-09 | -1.297170353477E-10 | 1.934407886281E-12 |
| 13 | 0.998 | 4.123047949243E-03 | 9.699026126763E-05 | -8.879918899736E-05 | 7.72183879433E-06 | -1.526991081164E-08 | -3.723714565596E-08 | 2.58801028042E-09 | -7.746219174144E-11 | 6.55188452632E-13 | 1.442359128943E-14 |
| 14 | -10.206 | -1.469122878023E-03 | 1.988576924689E-04 | -4.021302627667E-05 | 1.591787857753E-05 | -4.720235876104E-06 | 7.232628454205E-07 | -6.102697635322E-08 | 2.905513457311E-09 | -7.359307555438E-11 | 7.747182626715E-13 |
| 15 | -9.394 | -1.562864635686E-03 | -2.34496475211E-05 | 1.88661338925E-05 | -1.38616403042E-06 | -4.282581000087E-07 | 9.555086835892E-08 | -8.579506538162E-09 | 4.07451378632E-10 | -1.008997772128E-11 | 1.032328921434E-13 |
| 16 | 0.013 | -1.517430425474E-03 | 3.788667459738E-04 | -4.148390074448E-05 | 1.08313439396E-06 | 7.988062036856E-08 | -7.733460581697E-09 | 3.172558625455E-10 | -7.485494291213E-12 | 9.75566857215E-14 | -5.387099664893E-16 |
| 17 | -0.03 | -2.659956873209E-03 | 5.767682832606E-04 | -6.28364765183E-05 | 3.464385529899E-06 | -1.146576497537E-07 | 2.501089575132E-09 | -3.290535341749E-11 | 1.570383033731E-13 | 1.197132756223E-15 | -1.06941092087E-17 |
| 18 | -0.146 | -9.552318242971E-04 | 4.992380208691E-05 | 1.624491531525E-06 | -3.029744303558E-07 | 1.676196135839E-08 | -5.222075471587E-10 | 1.073106131075E-11 | -1.357295502069E-13 | 7.479809697271E-16 | 3.581395442698E-19 |
| 19 | 23.176 | -1.031767475957E-03 | 8.617413970297E-05 | -6.078672586529E-06 | 2.77517232896E-07 | -8.594035505141E-09 | 1.771562884935E-10 | -2.360329315596E-12 | 1.938944750371E-14 | -8.878058478421E-17 | 1.722687592987E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.58 | mm | 0.174 | printed | lens table of Example 300 in text.md |
| f_e1 | focal length of element 1 |  | 20 | mm | 1 | printed | lens table of Example 300 in text.md |
| f_e2 | focal length of element 2 |  | -43.9 | mm | 2.409 | printed | lens table of Example 300 in text.md |
| f_e3 | focal length of element 3 |  | 14.3 | mm | 0.715 | printed | lens table of Example 300 in text.md |
| f_e4 | focal length of element 4 |  | -31.8 | mm | 1.59 | printed | lens table of Example 300 in text.md |
| f_e5 | focal length of element 5 |  | -11.5 | mm | 0.575 | printed | lens table of Example 300 in text.md |
| f_e6 | focal length of element 6 |  | 6.5 | mm | 0.325 | printed | lens table of Example 300 in text.md |
| f_e7 | focal length of element 7 |  | -97.9 | mm | 11.981 | printed | lens table of Example 300 in text.md |
| f_e8 | focal length of element 8 |  | 598.4 | mm | 447.603 | printed | lens table of Example 300 in text.md |
| f_e9 | focal length of element 9 |  | -9.9 | mm | 0.495 | printed | lens table of Example 300 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
