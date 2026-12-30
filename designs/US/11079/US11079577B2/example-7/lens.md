# Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-7
- source: US11079577B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.41 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 15 elements and 4
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.41 to
17.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.41 | 65.865 | 2.5 | 12.261 | 2.239 | 8.01 | 14.739511 |
| 2 | 50 | 2.92 | 23.92 | 14.675 | 9.999 | 28.219 | 3.776 | 9.814 | 19.85091 |
| 3 | 67.9 | 2.92 | 17.64 | 2.075 | 19.897 | 17.697 | 2 | 11.61 | 28.182299 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 28.4969 | 14.488 | air | asphere |
| 3 | -5398.0521 | 2.1 | 1.69343 / 53.3 | element 2, asphere |
| 4 | 36.6732 | 8.665 | 1.85 / 27.03 | element 3 |
| 5 | 187.903 | d5 | air |  |
| 6 | 91.7611 | 6.648 | 1.804 / 46.6 | element 4 |
| 7 | -55.7166 | 1.5 | 1.84666 / 23.8 | element 5 |
| 8 | -203.7508 | 1 | air |  |
| 9 | 42.9517 | 1.5 | 1.84666 / 23.8 | element 6 |
| 10 | 26.9325 | 10.417 | 1.59319 / 67.9 | element 7 |
| 11 | -98.1277 | d11 | air |  |
| 12 | infinity | 2.82 | air | stop |
| 13 | -45.5709 | 1.3 | 1.804 / 46.6 | element 8 |
| 14 | 57.2932 | 0.868 | air |  |
| 15 | 120.2007 | 1.3 | 1.71999 / 50.27 | element 9 |
| 16 | 23.415 | 5.485 | 1.80809 / 22.74 | element 10 |
| 17 | -181.7727 | 8.145 | air |  |
| 18 | -482.8882 | 1.5 | 1.902 / 25.26 | element 11 |
| 19 | 32.5158 | 6.892 | 1.59319 / 67.9 | element 12 |
| 20 | -35.1691 | d20 | air |  |
| 21 | 47.0119 | 6.5 | 1.48749 / 70.32 | element 13 |
| 22 | -168.6086 | d22 | air |  |
| 23 | -111.3712 | 8.5 | 1.55332 / 71.68 | element 14, asphere |
| 24 | -71.1538 | d24 | air |  |
| 25 | -29.2568 | 1.5 | 1.67798 / 54.89 | element 15 |
| 26 | -86.3647 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.1815E-06 | 1.29143E-09 | -4.45637E-13 | 2.21668E-15 | -6.349E-19 |
| 3 | 0 | -1.73423E-07 | -4.20289E-10 | 7.96941E-13 | -4.23115E-16 | 0 |
| 23 | 0 | 2.52053E-06 | 5.96196E-09 | 1.22687E-12 | -9.60903E-15 | 0 |
| 26 | 0 | -3.00816E-06 | 2.06736E-09 | 2.50057E-11 | -4.88231E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.74 | mm | 0.059 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 45.41 deg, position 1 | 19.42 | mm | 0.388 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.18 | mm | 0.113 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
