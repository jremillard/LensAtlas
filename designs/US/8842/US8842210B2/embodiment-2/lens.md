# Zoom lens, 8 elements, 11.003 to 35.438 mm, f/1.855 to 5.095

- lens: US8842210B2/embodiment-2
- source: US8842210B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.003 to 35.438
- f_number: 1.855 to 5.095
- half_field_deg: 32.986 to 12.526
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has 8
elements and 8 aspheric surfaces. The focal length is 11.003 to 35.438 mm at f/1.855 to 5.095, with
a half field of 32.99 to 12.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.003 | 1.855 | 32.986 | 26.096 | 0.7 | 5.21 | 5.08 | 0.026775 |
| 2 | 19.632 | 3.414 | 21.613 | 10.604 | 1.9537 | 11.744 | 4.632 | 0.009885 |
| 3 | 35.438 | 5.095 | 12.526 | 2.75 | 2.133 | 26.173 | 3.931 | -0.039934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.6241 | 0.5 | 1.851348 / 40.1045 | element 1, asphere |
| 2 | 15.6174 | 4.03 | air | asphere |
| 3 | 23.4091 | 2.07 | 2.0027 / 19.317 | element 2 |
| 4 | 45 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 12.1036 | 3.15 | 1.77376 / 47.167 | element 3, asphere |
| 7 | 114.2156 | 0.1 | air | asphere |
| 8 | 16.6038 | 3.75 | 1.83481 / 42.7207 | element 4 |
| 9 | -35.7469 | 0.86 | 1.74901 / 26.3211 | element 5 |
| 10 | 7.1463 | 2.1 | air |  |
| 11 | 16.6769 | 2.5 | 1.536 / 56 | element 6 |
| 12 | -45.5368 | d12 | air |  |
| 13 | 16.5975 | 1.556 | 1.536 / 56 | element 7, asphere |
| 14 | 7.9469 | d14 | air | asphere |
| 15 | 38.6079 | 3.5 | 1.592014 / 67.0227 | element 8, asphere |
| 16 | -25.4583 | d16 | air | asphere |
| 17 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 18 | infinity | 0.15 | air |  |
| 19 | infinity | 0.5 | 1.556708 / 58.5624 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.80304E-05 | 3.48626E-07 | -1.63655E-09 | 2.42306E-12 |
| 2 | 0 | -4.34087E-05 | 1.4216E-07 | 1.04665E-09 | -1.2492E-11 |
| 6 | 0 | -5.02623E-05 | 2.00811E-07 | -9.38082E-09 | 1.97427E-10 |
| 7 | 0 | 5.26195E-06 | 4.88591E-07 | -5.23925E-09 | 1.75707E-10 |
| 13 | 0 | -8.5728E-04 | 1.69717E-05 | -1.82E-07 | 1.26042E-09 |
| 14 | 0 | -1.16374E-03 | 2.13885E-05 | -4.59796E-07 | 3.86935E-09 |
| 15 | 0 | 2.48695E-06 | 5.3888E-07 | -6.18114E-09 | 7.20872E-16 |
| 16 | 0 | 4.11603E-05 | 8.30781E-08 | -3.54062E-09 | -5.10862E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.003 | mm | 0.044 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19.632 | mm | 0.0785 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 35.438 | mm | 0.142 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
