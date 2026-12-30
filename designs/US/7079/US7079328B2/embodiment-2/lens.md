# Zoom lens, 9 elements, 5.6 to 16.8 mm, f/2.8 to 5.25

- lens: US7079328B2/embodiment-2
- source: US7079328B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 5.25
- half_field_deg: 29.45 to 9.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 9
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 5.25, with a half
field of 29.45 to 9.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.455 | 11.2349 | 2.8963 | 2.2103 |
| 2 | 9.699 | 3.91 | 16.98 | 5.5422 | 3.837 | 6.9622 |
| 3 | 16.8 | 5.245 | 9.745 | 0.1 | 8.5123 | 7.729 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.41 | 11 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 0.67 | air |  |
| 3 | -10.88 | 1 | 1.6204 / 60.3 | element 2, asphere |
| 4 | 23.19 | 1.9 | air |  |
| 5 | 29.47 | 1.37 | 1.7552 / 27.5 | element 3 |
| 6 | -52.76 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 30.73 | 1.37 | 1.7 / 48.1 | element 4, asphere |
| 9 | -20.07 | 0.1 | air |  |
| 10 | 11.11 | 3.54 | 1.4875 / 70.2 | element 5 |
| 11 | -8.53 | 0.1 | air |  |
| 12 | 15.11 | 1.53 | 1.6204 / 60.3 | element 6 |
| 13 | -18.43 | 1 | 1.7408 / 27.8 | element 7 |
| 14 | 5.27 | d14 | air |  |
| 15 | 14.03 | 1.1 | 1.744 / 44.8 | element 8 |
| 16 | 5.36 | d16 | air |  |
| 17 | 21.09 | 2.1 | 1.575 / 41.5 | element 9 |
| 18 | -7.31 | 0.1 | air | asphere |
| 19 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 20 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 23 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.9528E-04 | -2.4701E-06 | 2.311E-08 |
| 3 | 0 | -2.1296E-04 | -4.2742E-07 | 2.9407E-08 |
| 8 | 0 | -5.8394E-04 | -4.0436E-06 | -3.7473E-07 |
| 18 | 0 | 9.5204E-04 | -1.6085E-05 | 2.5809E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
