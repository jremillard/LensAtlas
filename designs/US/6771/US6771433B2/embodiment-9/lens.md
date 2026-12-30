# Zoom lens, 7 elements, 4.33 to 10.3 mm, f/2.71 to 4.04

- lens: US6771433B2/embodiment-9
- source: US6771433B2
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.3
- f_number: 2.71 to 4.04
- half_field_deg: 40.29 to 18.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 7 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.3 mm at f/2.71 to 4.04, with a half field of 40.29 to 18.95 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.71 | 40.29 | 11.7 | 1.45 | 3.52 | 0.999949 |
| 2 | 6.64 | not given | not given | 5.41 | 5.04 | 3.254 | 0.999642 |
| 3 | 10.3 | 4.04 | 18.95 | 1.3 | 10.74 | 2.651 | 1.000026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.129 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 6.828 | 1.16 | air |  |
| 3 | 16.225 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.651 | 1.47 | air | asphere |
| 5 | 9.174 | 2.39 | 1.74077 / 27.76 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.233 | 2.76 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -19.253 | 0.16 | air |  |
| 10 | -13.695 | 0.8 | 1.80518 / 25.46 | element 5 |
| 11 | 4.961 | 0.18 | air |  |
| 12 | 6.324 | 2.98 | 1.5168 / 64.2 | element 6 |
| 13 | -10.432 | d13 | air | asphere |
| 14 | 13.397 | 1.6 | 1.48749 / 70.44 | element 7, asphere |
| 15 | 153.379 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.27929E-03 | -4.75375E-05 | 1.7864E-06 | -2.09707E-07 | -3.99557E-09 | 8.29203E-10 | -2.46067E-11 | -3.28212E-18 |
| 8 | 0 | -2.23927E-04 | -9.69866E-06 | 1.89347E-06 | -1.48145E-07 | 0 | 0 | 0 | 0 |
| 13 | 0 | 8.10959E-04 | 4.46654E-05 | -1.33415E-06 | 3.10407E-07 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.22347E-04 | 2.09486E-05 | -1.79477E-06 | 6.82978E-08 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -3.28212E-18 |
| 8 | 0 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10 of surface 13: the patent prints the exponent as "--7" here and as -7 where it lists the
  coefficients again.
