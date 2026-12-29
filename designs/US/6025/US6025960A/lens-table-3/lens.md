# Zoom lens, 8 elements, 27.8 to 106.8 mm, f/4.6 to 10.2

- lens: US6025960A/lens-table-3
- source: US6025960A
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.8 to 106.8
- f_number: 4.6 to 10.2
- half_field_deg: 31.5 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 27.8 to 106.8 mm at f/4.6 to 10.2, with a half field of
31.5 to 9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 27.8 | 4.6 | 31.5 | 2.5368 | 12.6892 | 6.127612 |
| 2 | 54.5 | 6.85 | 17 | 8.951 | 5.5244 | 25.795618 |
| 3 | 106.8 | 10.2 | 9 | 13.0853 | 1.001 | 62.935793 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.2683 | 1.5051 | 1.84666 / 23.78 | element 1 |
| 2 | -82.5096 | 0.2059 | air |  |
| 3 | 22.439 | 2.8063 | 1.51823 / 58.9 | element 2 |
| 4 | -53.7689 | d4 | air |  |
| 5 | -14.1245 | 1.2479 | 1.816 / 46.62 | element 3 |
| 6 | 17.3979 | 0.2316 | air |  |
| 7 | 16.2602 | 2.0254 | 1.7552 / 27.51 | element 4 |
| 8 | -46.8538 | 0.7319 | air |  |
| 9 | infinity | 1.8336 | air | stop |
| 10 | 19.6204 | 1.4879 | 1.80518 / 25.42 | element 5 |
| 11 | 9.9819 | 4.0126 | 1.63246 / 63.82 | element 6 |
| 12 | -15.9375 | d12 | air | asphere |
| 13 | -20.5049 | 2.6406 | 1.71736 / 29.51 | element 7, asphere |
| 14 | -15.2839 | 1.7478 | air |  |
| 15 | -11.3428 | 1.2559 | 1.63246 / 63.82 | element 8 |
| 16 | 69.7644 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.0732 | 8.8528E-05 | 6.4277E-07 | -1.7012E-08 | 1.6039E-10 |
| 13 | 3.2591 | 1.0705E-04 | 4.8272E-07 | -1.8945E-10 | 6.0176E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.8 | mm | 0.111 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 54.5 | mm | 0.218 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 106.8 | mm | 0.427 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
