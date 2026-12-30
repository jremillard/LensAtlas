# Miniature camera lens, 6 elements, 2.88 mm, f/2

- lens: US11988815B2/example-8
- source: US11988815B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/2, with a half field of 48.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air |  |
| 2 | 2.0844 | 0.4264 | 1.535 / 55.69 | element 1, asphere |
| 3 | 8.6192 | 0.3444 | air | asphere |
| 4 | 24.6921 | 0.4957 | 1.535 / 55.69 | element 2, asphere |
| 5 | -3.9539 | 0.2919 | air | asphere |
| 6 | -1.256 | 0.22 | 1.671 / 19.24 | element 3, asphere |
| 7 | -2.7735 | 0.0614 | air | asphere |
| 8 | 17.5296 | 0.5393 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.9391 | 0.0659 | air | asphere |
| 10 | 19.3393 | 0.323 | 1.671 / 19.24 | element 5, asphere |
| 11 | 6.3019 | 0.1156 | air | asphere |
| 12 | 0.8532 | 0.4066 | 1.614 / 25.59 | element 6, asphere |
| 13 | 0.6911 | 0.5142 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.693645E+00 | -9.203591E-02 | 5.303724E-01 | -7.608580E+00 | 4.844793E+01 | -1.761319E+02 | 3.679089E+02 | -4.163666E+02 | 2.064688E+02 | -1.350499E+01 |
| 3 | 0.000000E+00 | -1.057204E-01 | 1.503430E-01 | -3.157436E+00 | 2.167690E+01 | -8.744531E+01 | 2.091924E+02 | -2.936360E+02 | 2.239320E+02 | -7.177253E+01 |
| 4 | 0.000000E+00 | -2.260770E-01 | 1.311550E+00 | -8.960279E+00 | 3.181448E+01 | -6.782970E+01 | 8.492986E+01 | -5.950916E+01 | 2.175404E+01 | -3.891827E+00 |
| 5 | 0.000000E+00 | -6.170039E-02 | -1.426672E+00 | 1.072066E+01 | -4.586513E+01 | 1.157908E+02 | -1.801451E+02 | 1.692993E+02 | -8.755901E+01 | 1.898649E+01 |
| 6 | 0.000000E+00 | -2.784290E-01 | -1.411069E+00 | 1.487710E+01 | -6.101536E+01 | 1.433567E+02 | -2.073229E+02 | 1.834408E+02 | -9.106395E+01 | 1.936269E+01 |
| 7 | 0.000000E+00 | -1.053741E-01 | -5.720653E-01 | 2.888685E+00 | -8.305704E+00 | 1.427718E+01 | -1.464211E+01 | 8.880166E+00 | -2.960592E+00 | 4.209900E-01 |
| 8 | 0.000000E+00 | 3.992187E-01 | -4.655850E-01 | 1.659183E-01 | 1.212391E-01 | -1.975378E-01 | 1.267587E-01 | -4.686484E-02 | 9.676046E-03 | -8.514674E-04 |
| 9 | 0.000000E+00 | 5.092453E-01 | -1.057145E-01 | -4.074535E-01 | 4.880590E-01 | -2.700781E-01 | 8.455074E-02 | -1.500977E-02 | 1.352302E-03 | -4.286996E-05 |
| 10 | -1.086950E+00 | 7.804914E-01 | -1.388777E+00 | 1.482594E+00 | -1.119806E+00 | 5.777621E-01 | -1.938565E-01 | 4.000163E-02 | -4.593684E-03 | 2.245918E-04 |
| 11 | 0.000000E+00 | 5.579223E-01 | -9.293681E-01 | 8.325527E-01 | -5.178188E-01 | 2.216141E-01 | -6.216477E-02 | 1.074351E-02 | -1.029459E-03 | 4.170112E-05 |
| 12 | -2.169930E+00 | -1.607932E-01 | -1.223920E-01 | 2.399357E-01 | -1.897259E-01 | 8.408052E-02 | -2.192097E-02 | 3.338849E-03 | -2.753265E-04 | 9.507839E-06 |
| 13 | -2.324078E+00 | -2.361665E-01 | 1.245717E-01 | -3.871233E-02 | 5.801273E-03 | -3.003244E-05 | -1.185925E-04 | 1.662669E-05 | -9.311396E-07 | 1.868537E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A20 of the surfaces 2 to 7 was missing in the file.
