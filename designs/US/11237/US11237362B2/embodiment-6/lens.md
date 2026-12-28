# Wide-angle lens, 4 elements, 0.95 mm, f/2.04

- lens: US11237362B2/embodiment-6
- source: US11237362B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.95
- f_number: 2.04
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.95 mm at f/2.04, with a half field of 51
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.007 | 0.254 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.179 | 0.207 | air | asphere |
| 3 | infinity | 0.107 | air | stop |
| 4 | -3.655 | 0.814 | 1.544 / 56 | element 2, asphere |
| 5 | -0.927 | 0.2 | air | asphere |
| 6 | infinity | -0.17 | air |  |
| 7 | 1.396 | 1.008 | 1.544 / 56 | element 3, asphere |
| 8 | -0.435 | 0.07 | air | asphere |
| 9 | -0.316 | 0.387 | 1.669 / 19.4 | element 4, asphere |
| 10 | -0.704 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1705 | 2.9678E+00 | -1.6485E+01 | 1.0267E+02 | -4.6809E+02 | 1.3561E+03 | -2.1581E+03 | 1.4061E+03 |
| 2 | 0 | 2.6156E+00 | 2.0574E+02 | -9.6418E+03 | 2.4694E+05 | -3.6417E+06 | 3.0824E+07 | -1.3702E+08 |
| 4 | 0 | 7.3589E-01 | 1.9551E+00 | 2.3081E+00 | -3.1195E+01 | 0 | 0 | 0 |
| 5 | 0 | -6.3194E-01 | 5.1275E+00 | -2.1236E+01 | 4.3079E+01 | -3.1132E+01 | 3.0159E+00 | 0 |
| 7 | -30.211 | 5.3831E-01 | 3.5417E-01 | -1.1617E+01 | 5.3037E+01 | -1.345E+02 | 1.9797E+02 | -1.534E+02 |
| 8 | -4.9961 | -2.1406E+00 | 1.7583E+01 | -8.4809E+01 | 2.3971E+02 | -4.0758E+02 | 4.0817E+02 | -2.1862E+02 |
| 9 | -2.4349 | -3.4146E-01 | 7.8338E+00 | -4.2327E+01 | 1.1589E+02 | -1.6913E+02 | 1.1183E+02 | 8.6334E+00 |
| 10 | -0.86964 | 1.1171E+00 | 3.304E-01 | -6.0965E+00 | 2.7017E+01 | -7.4845E+01 | 1.3663E+02 | -1.5964E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 2.4485E+08 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 4.7583E+01 | 0 |
| 8 | 4.7429E+01 | 0 |
| 9 | -5.1793E+01 | 1.9667E+01 |
| 10 | 1.0556E+02 | -2.9331E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.76 | mm | 0.00608 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
