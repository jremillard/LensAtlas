# Miniature camera lens, 5 elements, 2.646 mm

- lens: US9927599B1/table-2
- source: US9927599B1
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.646
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 2.646 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.936 | 0.431 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 5.242 | 0.036 | air | asphere |
| 3 | -14.236 | 0.221 | 1.651 / 21.51 | element 2, asphere |
| 4 | 4.21 | 0.188 | air | asphere |
| 5 | -26.855 | 0.13 | 1.689 / 31.3 | element 3, asphere |
| 6 | 322.422 | 0.3 | air | asphere |
| 7 | -3.152 | 0.494 | 1.5441 / 56.04 | element 4, asphere |
| 8 | -0.736 | 0.222 | air | asphere |
| 9 | -2.646 | 0.277 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.056 | 0.237 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68059 | 9.595E-02 | 6.4028E-02 | 1.7086E-01 | -1.1471E+00 | -1.8365E-01 | 5.9434E+00 | -1.8072E+01 |
| 2 | 56.396 | -4.8484E-01 | 1.3323E+00 | -2.0936E+00 | -1.0831E+00 | -2.0872E+00 | -8.9164E-01 | 1.0491E+01 |
| 3 | 263.9 | -1.357E-01 | 1.8681E+00 | -3.1829E+00 | 1.9779E+00 | 2.7895E+00 | -2.4271E+01 | 5.1592E+01 |
| 4 | 34.109 | 1.7511E-01 | 1.4017E+00 | -2.8223E+00 | 1.4573E-01 | 1.3082E+01 | 6.0896E+01 | -1.3805E+02 |
| 5 | 2238.1 | -7.1828E-01 | -2.3256E-01 | 1.9141E+00 | -1.7496E+01 | 1.5663E+01 | 1.7885E+02 | -3.4663E+02 |
| 6 | -99.019 | -5.5878E-01 | -9.1569E-02 | 3.3349E-01 | -2.1007E+00 | -2.5588E+00 | 3.3545E+01 | -4.2223E+01 |
| 7 | 2.82 | 7.0137E-05 | -5.0375E-02 | 3.2835E-01 | -1.1161E+00 | 1.3392E+00 | -3.2181E-01 | -2.0929E-01 |
| 8 | -3.4433 | -1.6516E-01 | 1E+00 | 3.503E+02 | 2.5541E-01 | -3.5905E-01 | 1.2029E-01 | 4.3023E-02 |
| 9 | -26.142 | -3.4328E-01 | 2.8658E-01 | -1.064E-01 | 1.8947E-02 | -1.17E-04 | -3.5026E-04 | 2.3196E-06 |
| 10 | -10.491 | -2.1685E-01 | 1E+00 | 5.681E+02 | -8.5094E-02 | 2.3746E-02 | -1.5011E-03 | -8.8708E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.646 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.014 | mm | 0.0161 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.907 | mm | 0.0393 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -35.965 | mm | 0.288 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.637 | mm | 0.0131 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.382 | mm | 0.0111 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -4.96752). The patent means something else, or the number was misread.
