# Zoom lens, 12 elements, 4.32 to 41.99 mm, f/1.65 to 2.88

- lens: US6606202B2/example-3
- source: US6606202B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.32 to 41.99
- f_number: 1.65 to 2.88
- half_field_deg: 24.3 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.32 to 41.99 mm at
f/1.65 to 2.88, with a half field of 24.3 to 3.1 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.32 | 1.65 | 24.3 | 0.95 | 20.15 | 3.38 | 3.34 | 1.791802 |
| 2 | 5.31 | not given | not given | 3.69 | 17.4 | 2.86 | 3.87 | 1.789036 |
| 3 | 17.49 | not given | not given | 14.69 | 6.4 | 1.1 | 5.63 | 1.78933 |
| 4 | 41.99 | 2.88 | 3.1 | 19.27 | 1.82 | 4.03 | 2.7 | 1.797498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.339 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 25.277 | 7.15 | 1.48749 / 70.2 | element 2 |
| 3 | -143.743 | 0.2 | air |  |
| 4 | 21.093 | 3.63 | 1.7725 / 49.6 | element 3 |
| 5 | 55.734 | d5 | air |  |
| 6 | 116.971 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 5.139 | 2.49 | air |  |
| 8 | -18.998 | 0.5 | 1.83481 / 42.7 | element 5 |
| 9 | 35.255 | 0.46 | air |  |
| 10 | 10.708 | 2.74 | 1.84666 / 23.9 | element 6 |
| 11 | -13.62 | 0.5 | 1.48749 / 70.2 | element 7 |
| 12 | 13.402 | d12 | air |  |
| 13 | infinity | 3.3 | air | stop |
| 14 | 12.95 | 2.02 | 1.7433 / 49.3 | element 8, asphere |
| 15 | 1012.66 | 4.45 | air |  |
| 16 | 18.159 | 0.5 | 1.84666 / 23.9 | element 9 |
| 17 | 7.41 | 2.59 | 1.48749 / 70.2 | element 10 |
| 18 | -123.906 | 1.19 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 12.94 | 2.5 | 1.7433 / 49.3 | element 11, asphere |
| 21 | -16.087 | 0.5 | 1.84666 / 23.9 | element 12 |
| 22 | -250.473 | d22 | air |  |
| 23 | infinity | 3.6 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.4116 | 2.7609E-05 | -8.5019E-07 | 3.619E-08 | -4.3523E-10 |
| 20 | 1.868 | -1.2375E-04 | -2.0008E-06 | 9.8823E-08 | -3.1643E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.32 | mm | 0.0173 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.31 | mm | 0.027 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.49 | mm | 0.087 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 41.99 | mm | 0.168 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
