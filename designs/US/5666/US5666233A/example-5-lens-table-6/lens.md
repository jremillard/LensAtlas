# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-5-lens-table-6
- source: US5666233A
- example: Example 5 lens table 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 5 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 14.782 | 7.488027 |
| 2 | 63.2 | 6.5 | 18.85 | 6.828 | 29.96875 |
| 3 | 105 | 9.2 | 11.6 | 2.053 | 67.257388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.904 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 40.547 | 4.3 | air | asphere |
| 3 | 71.758 | 3 | 1.7552 / 27.51 | element 2 |
| 4 | 21.718 | 0.8 | air |  |
| 5 | 25.852 | 6.7 | 1.5725 / 57.76 | element 3 |
| 6 | -15.632 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -64.507 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -29.838 | 4.8 | air |  |
| 10 | -11.82 | 1.8 | 1.72916 / 54.68 | element 5 |
| 11 | -72.467 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.9477E-05 | -1.9474E-07 | 3.9148E-09 | -2.8706E-11 |
| 2 | 0 | -1.5885E-06 | 2.5558E-07 | 6.9971E-09 | -3.5645E-11 |
| 8 | 0 | 4.1178E-05 | 2.2792E-07 | 1.6078E-09 | -1.0063E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 5 lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 5 lens table 6 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | lens table of Example 5 lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30 | mm | 0.12 | printed | lens table of Example 5 lens table 6 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 5 lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.3 | mm | 0.269 | printed | lens table of Example 5 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
