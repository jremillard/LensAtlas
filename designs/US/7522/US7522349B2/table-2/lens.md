# Zoom lens, 10 elements, 5.8 to 29 mm, f/2.8 to 4.9

- lens: US7522349B2/table-2
- source: US7522349B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 29
- f_number: 2.8 to 4.9
- half_field_deg: 39.3 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 10 elements
and 4 aspheric surfaces. The focal length is 5.8 to 29 mm at f/2.8 to 4.9, with a half field of 39.3
to 8.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.8 | 39.3 | 0.8 | 20.51 | 19.54 | 4.71 | 2.29 | 0.795201 |
| 2 | 18 | 4.5 | 13.7 | 13.07 | 8.22 | 7.25 | 14.46 | 1.01 | 0.7886 |
| 3 | 29 | 4.9 | 8.5 | 18.76 | 2.57 | 1.6 | 17.97 | 2.91 | 0.786981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.184 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 20.063 | 3.18 | 1.72916 / 54.7 | element 2 |
| 3 | 88.619 | d3 | air |  |
| 4 | 509.856 | 0.8 | 1.83481 / 42.7 | element 3, asphere |
| 5 | 7.883 | 4.59 | air |  |
| 6 | -13.267 | 0.7 | 1.72916 / 54.7 | element 4 |
| 7 | -71.438 | 0.1 | air |  |
| 8 | 33.633 | 2.72 | 1.84666 / 23.8 | element 5 |
| 9 | -37.422 | d9 | air |  |
| 10 | 9.35 | 3 | 1.58913 / 61.2 | element 6, asphere |
| 11 | -8.201 | 1.21 | 1.56138 / 45.2 | element 7 |
| 12 | -26.353 | 0.1 | air | asphere |
| 13 | 8.837 | 2.59 | 1.6968 / 55.5 | element 8 |
| 14 | 14.995 | 1.5 | 1.84666 / 23.8 | element 9 |
| 15 | 4.863 | d15 | air |  |
| 16 | 32.887 | 3 | 1.62041 / 60.3 | element 10, asphere |
| 17 | -12.536 | d17 | air |  |
| 18 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.6906E-05 | -3.4685E-07 | 8.8712E-10 |
| 10 | 0 | -1.4712E-04 | -1.9276E-07 | -2.322E-08 |
| 12 | 0 | 1.3723E-04 | 7.9423E-07 | -3.083E-08 |
| 16 | 0 | -1.4931E-04 | -1.0607E-06 | 1.7224E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 29 | mm | 0.116 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints fB = 0.00 for all positions. The focus lies further behind the last plate, at
  the distance in the table, so the image plane is not at the plate.
- Stop: the patent puts it 0.97 in front of surface 10.
