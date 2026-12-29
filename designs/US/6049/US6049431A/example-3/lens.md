# Zoom lens, 10 elements, 1 to 12.17 mm, f/1.85 to 2.22

- lens: US6049431A/example-3
- source: US6049431A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.17
- f_number: 1.85 to 2.22
- half_field_deg: 36.6 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 12.17 mm at f/1.85 to 2.22, with a half field of 36.6 to 3.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 36.6 | 0.19 | 5.09 | 2.08 | 0.843585 |
| 2 | 5.49 | not given | not given | 3.92 | 1.36 | 0.54 | 2.391398 |
| 3 | 12.17 | 2.22 | 3.5 | 4.97 | 0.31 | 1.15 | 1.796647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.344 | 0.48 | 1.84666 / 23.8 | element 1 |
| 2 | 8.606 | 1.53 | air |  |
| 3 | 9.181 | 1.55 | 1.496999 / 81.6 | element 2 |
| 4 | -62.757 | 0.06 | air |  |
| 5 | 11.779 | 0.89 | 1.603112 / 60.7 | element 3 |
| 6 | 108.069 | 0.06 | air |  |
| 7 | 6.61 | 0.74 | 1.772499 / 49.6 | element 4 |
| 8 | 16.506 | d8 | air |  |
| 9 | 18.922 | 0.18 | 1.882997 / 40.8 | element 5 |
| 10 | 1.878 | 0.74 | air |  |
| 11 | -2.705 | 0.18 | 1.696797 / 55.5 | element 6 |
| 12 | 3.241 | 0.27 | air |  |
| 13 | 4.032 | 0.45 | 1.84666 / 23.8 | element 7 |
| 14 | 53.762 | d14 | air |  |
| 15 | infinity | 0.33 | air | stop |
| 16 | 3.227 | 0.67 | 1.583126 / 59.4 | element 8, asphere |
| 17 | -12.252 | d17 | air |  |
| 18 | 3.711 | 0.21 | 1.84666 / 23.8 | element 9 |
| 19 | 1.59 | 0.05 | air |  |
| 20 | 1.731 | 0.94 | 1.583126 / 59.4 | element 10 |
| 21 | -4.201 | 1.21 | air | asphere |
| 22 | infinity | 1.17 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1.958 | 2.354E-06 | -9.759E-05 | -2.048E-04 | 5.77E-05 |
| 21 | -4.736 | -9.615E-03 | -1.403E-03 | -2.223E-03 | -5.09E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.49 | mm | 0.022 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.17 | mm | 0.0487 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
