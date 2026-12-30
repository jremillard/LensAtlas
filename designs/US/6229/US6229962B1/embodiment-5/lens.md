# Zoom lens, 11 elements, 5.2 to 29.98 mm, f/2.8 to 4.05

- lens: US6229962B1/embodiment-5
- source: US6229962B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 29.98
- f_number: 2.8 to 4.05
- half_field_deg: 39.2 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 11 elements and 2 aspheric surfaces. The focal length is 5.2 to 29.98 mm at f/2.8 to 4.05, with
a half field of 39.2 to 7.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 39.2 | 1 | 21.01 | 5 | 17.972709 |
| 2 | 14.499 | 3.25 | not given | 17.43 | 6.58 | 3 | 23.765516 |
| 3 | 29.977 | 4.05 | 7.6 | 25.02 | 1 | 1 | 31.269062 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 337.57 | 2.93 | 1.80518 / 25.42 | element 1 |
| 2 | 42.309 | 9.5 | 1.60311 / 60.64 | element 2 |
| 3 | -226.93 | 0.1 | air |  |
| 4 | 37.886 | 5 | 1.834 / 37.16 | element 3 |
| 5 | 120.528 | d5 | air |  |
| 6 | 35.26 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 9.8 | 6.18 | air |  |
| 8 | -32.518 | 1.01 | 1.816 / 46.62 | element 5 |
| 9 | 16.139 | 0.3 | air |  |
| 10 | 14 | 4.5 | 1.84666 / 23.78 | element 6 |
| 11 | -25 | 0.8 | air |  |
| 12 | -17.059 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 75.779 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -9.412 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | -13.64 | d16 | air |  |
| 17 | 25.424 | 4.19 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -16.36 | 7.09 | air | asphere |
| 19 | 37.426 | 1 | 1.84666 / 23.78 | element 10 |
| 20 | 13.72 | 5 | 1.60311 / 60.64 | element 11 |
| 21 | -20.381 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -4.72715E-20 | 2.08654E-06 | -5.32415E-08 | 1.13164E-09 |
| 18 | 0 | 1.07593E-04 | 1.56693E-06 | -2.26281E-08 | 5.89758E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14.499 | mm | 0.072 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 29.977 | mm | 0.15 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
