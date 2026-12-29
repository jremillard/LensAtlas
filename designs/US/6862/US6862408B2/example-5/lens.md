# Zoom lens, 6 elements, 4.401 to 12.8 mm, f/2.92 to 4.5

- lens: US6862408B2/example-5
- source: US6862408B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.401 to 12.8
- f_number: 2.92 to 4.5
- half_field_deg: 38.2 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 6 elements and 3
aspheric surfaces. The focal length is 4.401 to 12.8 mm at f/2.92 to 4.5, with a half field of 38.2
to 14.8 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.401 | 2.92 | 38.2 | 24.3 | 1.5 | 2.91 |
| 2 | 7.5 | 3.44 | 24.7 | 9.63 | 5.76 | 2.69 |
| 3 | 12.8 | 4.5 | 14.8 | 2 | 14.17 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.437 | 0.9 | 1.6935 / 53.21 | element 1 |
| 2 | 6.102 | 4.45 | air | asphere |
| 3 | 10.424 | 2.5 | 1.84666 / 23.78 | element 2 |
| 4 | 14.41 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.672 | 2.38 | 1.7725 / 49.6 | element 3, asphere |
| 7 | 14.357 | 1.96 | 1.84666 / 23.78 | element 4 |
| 8 | 4.57 | 2.33 | air |  |
| 9 | 9.382 | 2.78 | 1.497 / 81.54 | element 5 |
| 10 | -12.963 | d10 | air | asphere |
| 11 | 12.128 | 2.3 | 1.497 / 81.54 | element 6 |
| 12 | -293675319.751 | d12 | air |  |
| 13 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.59 | -1.00944E-05 | 1.47776E-09 | 1.53887E-08 | -1.91708E-10 |
| 6 | 0 | -2.83702E-04 | 3.75075E-07 | -9.53163E-07 | 3.40481E-09 |
| 10 | -2.651 | 5.36943E-09 | -1.9744E-11 | -1.52527E-09 | -1.68233E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.401 | mm | 0.0176 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.8 | mm | 0.0512 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
