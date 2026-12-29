# Zoom lens, 7 elements, 39 to 120 mm, f/5.6 to 12.8

- lens: US6735021B2/embodiment-1
- source: US6735021B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 120
- f_number: 5.6 to 12.8
- half_field_deg: 28.5 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system and a focusing method thereof".
It has 7 elements and 3 aspheric surfaces. The focal length is 39 to 120 mm at f/5.6 to 12.8, with a
half field of 28.5 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.5 | 1.67 | 13.4 | 8.598319 |
| 2 | 60 | 8 | 19.9 | 5.3 | 7.47 | 24.696991 |
| 3 | 120 | 12.8 | 10.3 | 8 | 1.69 | 71.307572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.139 | 2.27 | 1.49868 / 68.5 | element 1 |
| 2 | 32.056 | 1.51 | air |  |
| 3 | -12.893 | 1.8 | 1.847 / 35.5 | element 2, asphere |
| 4 | -53.925 | 0.6 | air |  |
| 5 | -98.89 | 2.4 | 1.54781 / 45.5 | element 3 |
| 6 | -12.406 | d6 | air |  |
| 7 | 26.337 | 3.16 | 1.49824 / 59.2 | element 4 |
| 8 | -11.661 | 1.4 | 1.804 / 46.6 | element 5 |
| 9 | -25.327 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -62.385 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -29.045 | 3.97 | air | 11 in the patent, asphere |
| 13 | -10.473 | 1.5 | 1.74701 / 53.6 | 12 in the patent, element 7 |
| 14 | -49.666 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 8.599E-06 | -1.556E-07 | 0 |
| 11 | 0 | -1.447E-05 | 1.655E-06 | -5.578E-09 |
| 12 | 0 | -8.858E-05 | 1.346E-06 | -6.474E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.58 | mm | 0.0343 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.68 | mm | 0.0987 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.16 | mm | 0.285 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
