# Miniature camera lens, 7 elements, 12 mm, f/1.82

- lens: US12461431B2/example-300
- source: US12461431B2
- example: Example 300, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.82
- half_field_deg: 24.25
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12 mm at f/1.82, with a half field of 24.25
degrees.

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
- Half field: 24.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.359 | air |  |
| 2 | 4.325 | 1.81 | 1.58 / 60.7 | element 1, asphere |
| 3 | -14.312 | 0.026 | air | asphere |
| 4 | 7.644 | 0.376 | 1.61 / 25.6 | element 2, asphere |
| 5 | 3.136 | 0.275 | air | asphere |
| 6 | 190.275 | 1.28 | 1.53 / 55.7 | element 3, asphere |
| 7 | -32.062 | 0.023 | air | asphere |
| 8 | 3.387 | 0.293 | 1.61 / 25.6 | element 4, asphere |
| 9 | 2.605 | 0.268 | air | asphere |
| 10 | 16.362 | 1.006 | 1.67 / 19.2 | element 5, asphere |
| 11 | -20.697 | 1.242 | air | asphere |
| 12 | -2.518 | 0.463 | 1.61 / 25.6 | element 6, asphere |
| 13 | -3.365 | 0.15 | air | asphere |
| 14 | 12.824 | 1.039 | 1.53 / 55.7 | element 7, asphere |
| 15 | 9.191 | 3.696 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.001777617147E-04 | 4.570033729444E-04 | -2.91068547353E-04 | 1.122485517703E-04 | -2.764867576284E-05 | 4.339155281122E-06 | -4.131103836365E-07 | 1.892383498457E-08 | 3.420404046406E-10 | -9.658259267485E-11 | 5.3078308209E-12 | -1.30988645833E-13 | 1.25000938143E-15 |
| 3 | 0 | 6.814240439509E-03 | 1.756295989919E-03 | -1.045612892693E-03 | 2.892971991406E-04 | -5.548657393281E-05 | 8.050635706724E-06 | -8.856435404772E-07 | 7.065842303004E-08 | -3.897329882691E-09 | 1.4218167643E-10 | -3.237071020932E-12 | 4.125603726309E-14 | -2.223645691797E-16 |
| 4 | 0 | -2.122305288123E-02 | 8.018710278928E-03 | -2.276977442663E-03 | 3.32658697849E-04 | 3.40702555262E-06 | -1.127259686914E-05 | 2.343430293883E-06 | -2.674094955175E-07 | 1.94126502401E-08 | -9.161922333484E-10 | 2.71935012114E-11 | -4.6009565486E-13 | 3.376374192178E-15 |
| 5 | 0 | -2.219724726513E-02 | 3.053440430608E-03 | 4.823042635962E-03 | -6.439396313277E-03 | 4.149919192533E-03 | -1.720107325943E-03 | 4.925083565895E-04 | -9.959751437357E-05 | 1.419660737671E-05 | -1.39444916949E-06 | 8.971722986693E-08 | -3.398519591822E-09 | 5.737801944831E-11 |
| 6 | 0 | 2.190056662251E-02 | -4.737738129708E-04 | -1.682870351876E-03 | 9.125946571248E-04 | -2.53450575714E-04 | 4.270109874759E-05 | -4.546004684103E-06 | 3.113996870646E-07 | -1.38728726482E-08 | 3.995495354802E-10 | -7.177890914143E-12 | 7.316925049727E-14 | -3.233495372293E-16 |
| 7 | 0 | 6.055426709864E-03 | -1.861482679145E-03 | -5.697101915553E-04 | 1.304580060104E-03 | -8.121438941585E-04 | 2.753315554409E-04 | -5.53132542545E-05 | 6.147999026619E-06 | -1.982789092941E-07 | -3.835734239111E-08 | 5.431862364774E-09 | -2.856799715303E-10 | 5.625966453258E-12 |
| 8 | 0 | -2.284692482226E-02 | -2.019153799824E-02 | 1.50157155345E-02 | -6.923124753233E-03 | 2.390017748533E-03 | -6.042204719E-04 | 1.087271242418E-04 | -1.370108406773E-05 | 1.18816856691E-06 | -6.892024311432E-08 | 2.53987060243E-09 | -5.356184857149E-11 | 4.90963736314E-13 |
| 9 | 0 | -1.961261642154E-02 | -1.659745267542E-02 | 1.369778396183E-02 | -5.757191107505E-03 | 1.467769354746E-03 | -1.951285604505E-04 | -1.007381208654E-05 | 1.077638646441E-05 | -2.520413227577E-06 | 3.631090612955E-07 | -3.872743821781E-08 | 2.948242632825E-09 | -1.1188922934E-10 |
| 10 | 0 | 1.268721190393E-02 | -4.098598242138E-03 | 5.443393902924E-03 | -3.718890987862E-03 | 2.043149517457E-03 | -9.492492040521E-04 | 3.302668576835E-04 | -8.060166362921E-05 | 1.34591854776E-05 | -1.485475575903E-06 | 9.990317104373E-08 | -3.349699002615E-09 | 2.634377284912E-11 |
| 11 | 0 | -1.45559053003E-03 | 6.248762282628E-03 | -1.243945921535E-02 | 1.661323329008E-02 | -1.494809708266E-02 | 9.38501721196E-03 | -4.196538887959E-03 | 1.344147295907E-03 | -3.058854658218E-04 | 4.824777196501E-05 | -5.011019004415E-06 | 3.080488399588E-07 | -8.488812768799E-09 |
| 12 | 0 | 4.61637361515E-02 | -1.888304639634E-02 | 1.139033602228E-02 | -5.663028580401E-03 | 1.959009128497E-03 | -4.778791473819E-04 | 8.366739881803E-05 | -1.039972245179E-05 | 8.836277093355E-07 | -4.92382303235E-08 | 1.706842469438E-09 | -3.329075650959E-11 | 2.789715884765E-13 |
| 13 | 0 | 4.299089811738E-02 | -2.131689566613E-02 | 1.535557194767E-02 | -8.254456109908E-03 | 2.828176070084E-03 | -5.40945627271E-04 | 1.459433880906E-05 | 2.215745013405E-05 | -6.590729786784E-06 | 9.875066320723E-07 | -8.644312311736E-08 | 4.213091730892E-09 | -8.881966315176E-11 |
| 14 | 0 | -2.539255735644E-02 | 3.333369688229E-03 | 3.683050425306E-03 | -4.102395854935E-03 | 2.279101744522E-03 | -8.504993561908E-04 | 2.270317716395E-04 | -4.380586569281E-05 | 6.048957281735E-06 | -5.815853602225E-07 | 3.687613306291E-08 | -1.381567075433E-09 | 2.308922648447E-11 |
| 15 | 0 | -2.112919313706E-02 | 2.342563094933E-03 | 7.480243662735E-04 | -8.42773228175E-04 | 3.953078214926E-04 | -1.199861275436E-04 | 2.540564035791E-05 | -3.823831060094E-06 | 4.074253407167E-07 | -3.002311801417E-08 | 1.454704401608E-09 | -4.169149862491E-11 | 5.357849652566E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.18 | printed | lens table of Example 300 in text.md |
| f_e1 | focal length of element 1 |  | 5.882 | mm | 0.294 | printed | lens table of Example 300 in text.md |
| f_e2 | focal length of element 2 |  | -8.88 | mm | 0.444 | printed | lens table of Example 300 in text.md |
| f_e3 | focal length of element 3 |  | 51.241 | mm | 3.282 | printed | lens table of Example 300 in text.md |
| f_e4 | focal length of element 4 |  | -21.303 | mm | 1.065 | printed | lens table of Example 300 in text.md |
| f_e5 | focal length of element 5 |  | 13.648 | mm | 0.682 | printed | lens table of Example 300 in text.md |
| f_e6 | focal length of element 6 |  | -20.435 | mm | 1.022 | printed | lens table of Example 300 in text.md |
| f_e7 | focal length of element 7 |  | -67.173 | mm | 5.64 | printed | lens table of Example 300 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
