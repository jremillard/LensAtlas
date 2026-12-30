# Zoom lens, 8 elements, 39.32 to 68.8 mm, f/5.6 to 8

- lens: US6608970B1/lens-table-4
- source: US6608970B1
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.32 to 68.8
- f_number: 5.6 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 39.32 to 68.8 mm at f/5.6 to
8. The table gives 2 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.32 | 5.6 | not given | 10.41 | 8.007102 |
| 2 | 68.8 | 8 | not given | 4.97 | 30.35908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.6916 | 2.5097 | 1.64 / 60.07 | element 1 |
| 2 | 125.8189 | 1.5 | air |  |
| 3 | -17.3146 | 1.3 | 1.83481 / 42.72 | element 2 |
| 4 | 19.256 | 4.6896 | 1.48749 / 70.23 | element 3 |
| 5 | -17.0261 | 0.3343 | air |  |
| 6 | 25.8172 | 1.3003 | 1.816 / 46.62 | element 4 |
| 7 | 11.6066 | 3.7788 | 1.54072 / 47.23 | element 5 |
| 8 | -16.9552 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -50.5627 | 2.1 | 1.58423 / 30.49 | element 6, asphere |
| 11 | -34.5187 | 3.6221 | air | asphere |
| 12 | -10.0258 | 1.3676 | 1.48749 / 70.23 | element 7 |
| 13 | -15.5406 | 1.9881 | air |  |
| 14 | -11.5945 | 1.5 | 1.72916 / 54.68 | element 8 |
| 15 | -32.3698 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.3507E-04 | 1.5016E-06 | -2.4143E-08 | 2.3236E-10 |
| 11 | 0 | 4.2314E-05 | 6.3704E-07 | -1.3199E-08 | 1.1577E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 68.8 | mm | 0.275 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
