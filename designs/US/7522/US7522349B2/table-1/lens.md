# Zoom lens, 10 elements, 4.6 to 23 mm, f/2.6 to 4.9

- lens: US7522349B2/table-1
- source: US7522349B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 23
- f_number: 2.6 to 4.9
- half_field_deg: 38.9 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 10 elements
and 4 aspheric surfaces. The focal length is 4.6 to 23 mm at f/2.6 to 4.9, with a half field of 38.9
to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 11, at the distance s11 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | s11 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 2.6 | 38.9 | 0.5 | 13.62 | 12.72 | 4.08 | 0.593131 |
| 2 | 10.75 | 3.4 | 18 | 7.52 | 6.6 | 5.7 | 9.56 | 0.591401 |
| 3 | 23 | 4.9 | 8.7 | 11.71 | 2.41 | 1.51 | 18.59 | 0.585175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.469 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 16.214 | 3.82 | 1.72916 / 54.7 | element 2 |
| 3 | 140.015 | d3 | air |  |
| 4 | 125.764 | 0.8 | 1.883 / 40.8 | element 3, asphere |
| 5 | 5.743 | 3.68 | air |  |
| 6 | -21.767 | 1 | 1.8061 / 40.9 | element 4, asphere |
| 7 | 62.149 | 0.1 | air |  |
| 8 | 14.885 | 2.5 | 1.84666 / 23.8 | element 5 |
| 9 | -23.505 | 0.5 | air |  |
| 10 | -18.76 | 1 | 1.7725 / 49.6 | element 6 |
| 11 | 527.32 | d11 | air |  |
| 12 | 7.137 | 2.7 | 1.58636 / 60.9 | element 7, asphere |
| 13 | -13.285 | 0.1 | air | asphere |
| 14 | 5.747 | 1.64 | 1.48749 / 70.2 | element 8 |
| 15 | 13.408 | 0.8 | 1.84666 / 23.8 | element 9 |
| 16 | 4.033 | d16 | air |  |
| 17 | 15.332 | 2.54 | 1.58913 / 61.2 | element 10 |
| 18 | -26.683 | 2.3 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.61 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.7612E-04 | -9.9892E-07 | -1.6228E-10 | 0 |
| 6 | 0 | -5.9331E-06 | -4.8249E-06 | 4.6332E-08 | 1.6605E-09 |
| 12 | 0 | -5.0736E-04 | -4.7667E-06 | -9.0896E-07 | 0 |
| 13 | 0 | 1.7827E-04 | -3.9261E-06 | -9.3137E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 10.75 | mm | 0.043 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints fB = 0.00 for all positions. The focus lies further behind the last plate, at
  the distance in the table, so the image plane is not at the plate.
- Stop: the patent puts it 0.9 in front of surface 12.
