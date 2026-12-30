# Endoscope objective, 7 elements, 0.64 to 0.62 mm, f/3

- lens: US10101575B2/example-7
- source: US10101575B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.64 to 0.62
- f_number: 3
- half_field_deg: 44.075 to 44.935
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 7 elements with spherical surfaces only. The focal length is 0.64 to 0.62 mm at f/3, with a
half field of 44.075 to 44.935 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d25 |
|---|---|---|---|---|---|---|
| 1 | 0.64 | 3 | 44.075 | 0.01 | 1.18 | -0.017525 |
| 2 | 0.62 | 3 | 44.935 | 1.41 | 0.01 | -0.059653 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.044 | 0.51 | air |  |
| 3 | infinity | 0.4 | 1.521 / 65.12 |  |
| 4 | infinity | 0.19 | air |  |
| 5 | -1.668 | 0.41 | 1.84666 / 23.78 | element 2 |
| 6 | -1.756 | 0.1 | air |  |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 0.02 | air |  |
| 9 | 2.07 | 0.35 | 1.84666 / 23.78 | element 3 |
| 10 | 2 | 0.07 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 0.1 | air | stop |
| 14 | 6.829 | 0.5 | 1.883 / 40.76 | element 4 |
| 15 | -2.715 | 0.31 | 1.71999 / 50.23 | element 5 |
| 16 | -5.63 | 0.31 | air |  |
| 17 | 2.888 | 0.89 | 1.72916 / 54.68 | element 6 |
| 18 | -1.087 | 0.3 | 1.95906 / 17.47 | element 7 |
| 19 | -2.708 | 0.32 | air |  |
| 20 | infinity | 0.4 | 1.523 / 58.59 |  |
| 21 | infinity | 0.02 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 0 | 1.513 / 64.01 |  |
| 24 | infinity | 0.65 | 1.5051 / 63.26 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.64 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 0.62 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
