# Zoom projection lens, 10 elements, 28.9 to 86.89 mm, f/3.83 to 5.88

- lens: US6710931B1/example-6
- source: US6710931B1
- example: Example 6, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 86.89
- f_number: 3.83 to 5.88
- half_field_deg: 36.8 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.9 to 86.89 mm at f/3.83 to 5.88, with a half field of 36.8 to 14
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.83 | 36.8 | 34.38 | 2 | 14.09 | 0 | 38.719113 |
| 2 | 50.02 | not given | not given | 12.71 | 6.87 | 9.21 | 13.06 | 38.734645 |
| 3 | 86.89 | 5.88 | 14 | 1.09 | 12.46 | 3.62 | 36.8 | 38.737349 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.748 | 1.8 | 1.622992 / 58.2 | element 1 |
| 2 | 18.35 | 9.59 | air |  |
| 3 | -90.75 | 1.6 | 1.622992 / 58.2 | element 2 |
| 4 | 43.103 | 0.15 | air |  |
| 5 | 28.478 | 2.62 | 1.84666 / 23.8 | element 3 |
| 6 | 48.635 | d6 | air |  |
| 7 | 50.008 | 2 | 1.701536 / 41.2 | element 4 |
| 8 | -267.513 | 0.1 | air |  |
| 9 | 26.915 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.023 | 5.26 | 1.603112 / 60.6 | element 6 |
| 11 | -101.063 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -68.91 | 0.8 | 1.688931 / 31.1 | element 7 |
| 14 | 13.828 | 2.64 | 1.84666 / 23.8 | element 8 |
| 15 | 39.654 | d15 | air |  |
| 16 | -90.382 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | -205.313 | 0.4 | air | asphere |
| 18 | -190.913 | 2.42 | 1.51633 / 64.1 | element 10 |
| 19 | -29.325 | d19 | air |  |
| 20 | infinity | d20 | air | flare cutter, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.91256E-05 | 4.84357E-08 | -2.85693E-10 | 1.98932E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 50.02 | mm | 0.25 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 86.89 | mm | 0.43 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints radius 6 as "48 635". It is 48.635.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
