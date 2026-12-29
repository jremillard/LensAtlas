# Zoom lens, 13 elements, 39.3 to 145 mm, f/4.5 to 11.3

- lens: US5159494A/embodiment-2
- source: US5159494A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.3 to 145
- f_number: 4.5 to 11.3
- half_field_deg: 28.83 to 9.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
3 aspheric surfaces. The focal length is 39.3 to 145 mm at f/4.5 to 11.3, with a half field of 28.83
to 9.27 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.83 | 2.09 | 18.625 | 8.292814 |
| 2 | not given | not given | not given | 14.802 | 5.522 | 50.885891 |
| 3 | 132.6 | 7.71 | 9.265 | 18.166 | 1.539 | 87.885759 |
| 4 | 145 | 11.3 | not given | 18.577 | 0.817 | 98.708897 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5475.5289 | 1.72 | 1.834 / 37.16 | element 1 |
| 2 | 50.6199 | 1.2 | air |  |
| 3 | 79.7805 | 3.65 | 1.64 / 60.09 | element 2 |
| 4 | 413.2292 | 0.2 | air |  |
| 5 | 33.499 | 5.25 | 1.497 / 81.61 | element 3 |
| 6 | -110.0606 | d6 | air |  |
| 7 | -32.002 | 1.62 | 1.841 / 43.23 | element 4 |
| 8 | 21.9789 | 1.308 | air |  |
| 9 | 27.9975 | 2.72 | 1.78472 / 25.68 | element 5, asphere |
| 10 | -41.0641 | 2 | air |  |
| 11 | -23.2209 | 1.85 | 1.7 / 48.08 | element 6 |
| 12 | -30.0726 | 3.85 | air |  |
| 13 | infinity | 2.15 | air | stop |
| 14 | -232.0353 | 2.75 | 1.618 / 63.38 | element 7 |
| 15 | -36.8408 | 0.35 | air |  |
| 16 | 65.9953 | 3.24 | 1.60881 / 58.94 | element 8 |
| 17 | -28.2241 | 0.585 | air |  |
| 18 | -24.1104 | 1.75 | 1.7847 / 26.22 | element 9 |
| 19 | 52.7043 | 0.855 | air |  |
| 20 | 61.9805 | 4 | 1.6172 / 54.04 | element 10 |
| 21 | -22.1366 | d21 | air | asphere |
| 22 | 193.4725 | 3.35 | 1.7847 / 26.22 | element 11 |
| 23 | -36.736 | 0.95 | air | asphere |
| 24 | -36.468 | 1.45 | 1.7725 / 49.66 | element 12 |
| 25 | 40.3314 | 5.45 | air |  |
| 26 | -26.1119 | 1.75 | 1.7352 / 41.08 | element 13 |
| 27 | -69.2496 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.6572E-06 | -1.0996E-08 | 4.4878E-10 | -3.4885E-12 |
| 21 | 0 | 9.7261E-06 | 1.9926E-08 | -3.6802E-10 | 2.0193E-12 |
| 23 | 0 | -6.878E-07 | 9.9067E-09 | 6.9513E-11 | -4.9493E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 132.6 | mm | 0.53 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 145 | mm | 0.58 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 4 is the extended telephoto position ET of the patent. The focal length of position 2 is
  not printed.
