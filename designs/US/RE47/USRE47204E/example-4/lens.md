# Zoom lens, 7 elements, 4.7 to 27.01 mm, f/3.4 to 6.52

- lens: USRE47204E/example-4
- source: USRE47204E
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 27.01
- f_number: 3.4 to 6.52
- half_field_deg: 43.09 to 7.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.7 to 27.01 mm at f/3.4
to 6.52, with a half field of 43.09 to 7.65 degrees. The table gives 3 positions.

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
| 1 | 4.7 | 3.4 | 43.095 | 18.47 | 3.84 | 3.31 |
| 2 | 10.51 | 4.93 | 19.43 | 6.37 | 9.46 | 3.77 |
| 3 | 27.01 | 6.52 | 7.65 | 0.81 | 27.33 | 3.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.388 | 0.4 | 1.72916 / 54.68 | element 1 |
| 2 | 6.785 | 1.78 | air |  |
| 3 | 11.904 | 1.69 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 27.575 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.467 | 1.71 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -20.023 | 0.12 | air | asphere |
| 8 | 7.621 | 1.35 | 1.7725 / 49.6 | element 4 |
| 9 | infinity | 0.4 | 1.68893 / 31.07 | element 5 |
| 10 | 3.618 | d10 | air |  |
| 11 | -55.556 | 1.6 | 1.53071 / 55.69 | element 6 |
| 12 | -9.756 | d12 | air | asphere |
| 13 | -56 | 0.4 | 1.53071 / 55.69 | element 7, asphere |
| 14 | -57.65 | 0.3 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.10813E-04 | 1.52043E-06 | 0 | 0 |
| 4 | 0 | -3.7565E-04 | 1.62042E-06 | -1.43158E-08 | -2.87193E-09 |
| 6 | 0 | -6.66112E-04 | -2.17841E-05 | 9.34287E-07 | -7.54418E-08 |
| 7 | 0 | 3.58972E-04 | -8.61359E-06 | 0 | 0 |
| 12 | 0 | 1.07879E-04 | 2.97445E-06 | 0 | 0 |
| 13 | 0 | -2.10229E-03 | 4.77762E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.51 | mm | 0.042 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 27.01 | mm | 0.108 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
