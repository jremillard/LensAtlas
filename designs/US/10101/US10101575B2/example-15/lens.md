# Endoscope objective, 9 elements, 1.1 to 1.4 mm, f/7.55 to 7.32

- lens: US10101575B2/example-15
- source: US10101575B2
- example: Example 15, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.1 to 1.4
- f_number: 7.55 to 7.32
- half_field_deg: 79.995 to 45.06
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 9 elements with spherical surfaces only. The focal length is 1.1 to 1.4 mm at f/7.55 to 7.32,
with a half field of 79.995 to 45.06 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1.1 | 7.55 | 79.995 | 0.2 | 1.9 | -0.104901 |
| 2 | 1.4 | 7.32 | 45.06 | 1.8 | 0.3 | -0.696352 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.76 | element 1 |
| 2 | 1.108 | 1.17 | air |  |
| 3 | -2.1 | 1.64 | 1.72916 / 54.68 | element 2 |
| 4 | -2.34 | 0.05 | air |  |
| 5 | 5.895 | 1.03 | 1.7725 / 49.6 | element 3 |
| 6 | -2.751 | 0.34 | 1.95906 / 17.47 | element 4 |
| 7 | -4.576 | d7 | air |  |
| 8 | infinity | 0.03 | air | stop |
| 9 | -17.951 | 0.3 | 1.7725 / 49.6 | element 5 |
| 10 | 1.424 | 0.5 | 1.5927 / 35.31 | element 6 |
| 11 | 22.538 | d11 | air |  |
| 12 | 4.648 | 1.4 | 1.48749 / 70.23 | element 7 |
| 13 | -3.193 | 0.05 | air |  |
| 14 | 5.299 | 1.7 | 1.48749 / 70.23 | element 8 |
| 15 | -2.13 | 0.24 | 1.95906 / 17.47 | element 9 |
| 16 | -5.59 | 1.38 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.01 | 1.513 / 64.01 |  |
| 19 | infinity | 0.65 | 1.5051 / 63.26 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.1 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 1.4 | mm | 0.051 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
