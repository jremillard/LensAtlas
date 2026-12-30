# Camera lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/table-7
- source: US9488812B2
- example: Table 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and 16 aspheric surfaces. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.330586 | air |  |
| 3 | infinity | 0.0999981 | air | stop |
| 4 | 4.7924242 | 1.1967433 | 1.497 / 81.61 | element 1, asphere |
| 5 | -1.013965 | 1.7822256 | 1.56883 / 56.04 | element 2 |
| 6 | -2.0859 | 0.6455099 | air | asphere |
| 7 | 22.0437595 | 2.3410094 | 1.84666 / 23.78 | element 3, asphere |
| 8 | -8.996822 | 1.0534341 | air | asphere |
| 9 | -0.9485915 | 1.5898679 | 1.6968 / 55.46 | element 4, asphere |
| 10 | -1.3216959 | 0.3701573 | air | asphere |
| 11 | -5.5587778 | 3.7374191 | 1.713 / 53.94 | element 5, asphere |
| 12 | -8.3626145 | 4.241146 | air | asphere |
| 13 | 2.792356 | 2.1533553 | 1.497 / 81.61 | element 6, asphere |
| 14 | -2.0953558 | 0.1026413 | air | asphere |
| 15 | 3.5431426 | 0.50001 | 1.70154 / 41.15 | element 7, asphere |
| 16 | 1.7026495 | 0.954751 | air | asphere |
| 17 | -0.8004187 | 0.5014478 | 1.84666 / 23.78 | element 8, asphere |
| 18 | -1.6741317 | 0.1064285 | air | asphere |
| 19 | 1.326102 | 2.1648015 | 1.713 / 53.94 | element 9, asphere |
| 20 | 1.8840294 | 0.8440608 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.8992454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 5.86 | -0.0159 | 0.0233 | -0.0454 | 0.0387 | 0.00466 | -0.00508 |
| 6 | -4.37 | -0.0546 | 0.0246 | -0.0117 | 0.00339 | -5.29E-04 | 3.46E-05 |
| 7 | 2.33 | -0.00275 | 0.00695 | -0.00362 | 0.00116 | -1.87E-04 | 1.11E-05 |
| 8 | 4.92 | -0.0113 | -0.00332 | 0.00147 | 1.55E-04 | 2.68E-05 | 9.25E-07 |
| 9 | -6.25 | -0.16 | 0.035 | 0.00639 | -0.0034 | 4.85E-04 | -2.49E-05 |
| 10 | -0.742 | 0.0456 | -0.0143 | 0.00475 | -5.13E-04 | 1.99E-05 | -6.77E-07 |
| 11 | -4.96 | 0.0529 | -0.00921 | 5.97E-04 | 4.2E-05 | -7.27E-06 | 2.25E-07 |
| 12 | 0.322 | -0.00241 | 0.00138 | -3.86E-04 | 5.96E-05 | -4.22E-06 | 1.48E-07 |
| 13 | 0.771 | -0.00956 | -0.00366 | -4.6E-04 | -1.74E-04 | -3.24E-05 | -1.32E-06 |
| 14 | -5.61 | -0.0238 | 0.00209 | 9E-06 | -5.99E-04 | 1.92E-04 | -1.78E-05 |
| 15 | 3.23 | -0.102 | -0.00147 | -0.00323 | 0.00635 | -0.00222 | 2.09E-04 |
| 16 | -0.321 | -0.174 | 0.0272 | -0.0211 | 0.0121 | -0.00318 | 3.19E-04 |
| 17 | -4.03 | -0.022 | 0.0819 | -0.0815 | 0.0386 | -0.00928 | 8.87E-04 |
| 18 | -5.26 | -0.0275 | 0.0479 | -0.0196 | 0.00719 | -0.0016 | 1.16E-04 |
| 19 | -5.8 | 2.64E-05 | -0.00221 | -7.48E-04 | 5.03E-04 | -8.98E-05 | 4.32E-06 |
| 20 | -4.56 | 0.00108 | -0.00199 | 2.98E-04 | -4.02E-05 | 1.87E-06 | -1.25E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.063 | mm | 0.0163 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The aspheric terms were missing or wrong here. The table is now complete, from the text of the
  patent.
