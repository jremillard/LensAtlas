# Zoom lens, 7 elements, 4.414 to 13.501 mm, f/2.82 to 4.5

- lens: US6862408B2/example-4
- source: US6862408B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.414 to 13.501
- f_number: 2.82 to 4.5
- half_field_deg: 38 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 7 elements and 3
aspheric surfaces. The focal length is 4.414 to 13.501 mm at f/2.82 to 4.5, with a half field of 38
to 14.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.414 | 2.82 | 38 | 24.68 | 0.18 | 3.35 |
| 2 | 8.084 | 3.46 | 23.2 | 8.98 | 5.91 | 3.45 |
| 3 | 13.501 | 4.5 | 14.1 | 2 | 15.38 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.617 | 2.12 | 1.6935 / 53.21 | element 1 |
| 2 | 6.538 | 3.55 | air | asphere |
| 3 | 11.87 | 2.17 | 1.84666 / 23.78 | element 2 |
| 4 | 19.01 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.378 | 2.86 | 1.7725 / 49.6 | element 3, asphere |
| 7 | 11.272 | 0.69 | 1.84666 / 23.78 | element 4 |
| 8 | 4.648 | 2.91 | air |  |
| 9 | 13.776 | 2.24 | 1.58913 / 61.14 | element 5 |
| 10 | -20.661 | d10 | air | asphere |
| 11 | 14.943 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | 7.838 | 3.29 | 1.7725 / 49.6 | element 7 |
| 13 | -8009.973 | d13 | air |  |
| 14 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.664 | -1.46542E-11 | 8.11091E-10 | -4.88691E-12 | -4.13146E-11 |
| 6 | -0.006 | -2.90892E-04 | 1.51972E-06 | -1.20416E-06 | 3.30172E-09 |
| 10 | -4.43 | 7.07242E-13 | -3.27642E-11 | -1.02075E-10 | 9.05277E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.414 | mm | 0.0177 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.084 | mm | 0.0323 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 13.501 | mm | 0.054 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
