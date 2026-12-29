# Zoom lens, 6 elements, 8 to 22.2 mm, f/2.7 to 4.9

- lens: US6597513B2/embodiment-6
- source: US6597513B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 22.2
- f_number: 2.7 to 4.9
- half_field_deg: 31.5 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 8 to 22.2 mm at f/2.7 to 4.9, with a half field of 31.5 to
11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.7 | 31.5 | 18.85 | 6.25 | 4.77 | 0.01632 |
| 2 | 13.5 | 3.5 | 19.4 | 8.5 | 12.68 | 4.13 | 0.019917 |
| 3 | 22.2 | 4.9 | 11.9 | 2.56 | 21.95 | 3.2 | 0.035292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1863.387 | 1 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 8.149 | 3.9 | air |  |
| 3 | 13.31 | 1.74 | 1.84666 / 23.8 | element 2 |
| 4 | 22.638 | d4 | air |  |
| 5 | infinity | 1 | air | stop in the patent, stop |
| 6 | 7.991 | 2.89 | 1.58913 / 61.2 | 5 in the patent, element 3, asphere |
| 7 | -22.555 | 0.1 | air | 6 in the patent, asphere |
| 8 | 12.731 | 2.3 | 1.804 / 46.6 | 7 in the patent, element 4 |
| 9 | -95.755 | 1 | 1.74077 / 27.8 | 8 in the patent, element 5 |
| 10 | 5.115 | d10 | air | 9 in the patent |
| 11 | 29.496 | 2 | 1.6935 / 53.2 | 10 in the patent, element 6 |
| 12 | -43.754 | d12 | air | 11 in the patent |
| 13 | infinity | 2.7 | 1.51633 / 64.1 | 12 in the patent |
| 14 | infinity | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.0127E-04 | -7.7813E-08 |
| 6 | 0 | -2.3242E-04 | -1.6565E-06 |
| 7 | 0 | 1.5153E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
