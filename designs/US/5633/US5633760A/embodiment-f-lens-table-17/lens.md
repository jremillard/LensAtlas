# Zoom lens, 7 elements, 28.388 to 54.875 mm, f/3.9 to 7.6

- lens: US5633760A/embodiment-f-lens-table-17
- source: US5633760A
- example: Embodiment f lens table 17, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.388 to 54.875
- f_number: 3.9 to 7.6
- half_field_deg: 36.7 to 21.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.388 to 54.875 mm at f/3.9 to 7.6, with a half field of 36.7 to
21.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3882 | 3.9 | 36.7 | 12.2037 | 7.014405 |
| 2 | 40.1894 | not given | not given | 6.3517 | 20.838653 |
| 3 | 54.8754 | 7.6 | 21.45 | 2.5843 | 38.042297 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0356 | 1.507 | 1.64 / 60 | element 1 |
| 2 | 8.5229 | 3.7674 | air |  |
| 3 | 10.7075 | 4.1441 | 1.60717 / 40.3 | element 2 |
| 4 | -37.7683 | 0.7535 | air |  |
| 5 | -15.5873 | 1.8837 | 1.80384 / 33.9 | element 3 |
| 6 | 11.6772 | 4.1441 | 1.51454 / 54.6 | element 4 |
| 7 | -17.5812 | 0.2512 | air |  |
| 8 | -143.1975 | 3.1395 | 1.58913 / 61.1 | element 5, asphere |
| 9 | -12.263 | 1.4652 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -43.4284 | 3.0139 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -27.6061 | 5.2744 | air |  |
| 13 | -10.9566 | 1.507 | 1.6968 / 55.6 | element 7 |
| 14 | -56.8827 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.1 | -5.08E-05 | -1.729E-07 | 0 | 0 |
| 11 | 0.1 | 3.664E-05 | 3.448E-07 | -1.171E-09 | 1.821E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3882 | mm | 0.114 | printed | lens table of Embodiment f lens table 17 in text.md |
| f_2 | focal length | position 2 | 40.1894 | mm | 0.161 | printed | lens table of Embodiment f lens table 17 in text.md |
| f_3 | focal length | position 3 | 54.8754 | mm | 0.22 | printed | lens table of Embodiment f lens table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
