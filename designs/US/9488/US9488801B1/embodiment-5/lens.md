# Miniature camera lens, 4 elements, 3.499 mm, f/2.23

- lens: US9488801B1/embodiment-5
- source: US9488801B1
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.499
- f_number: 2.23
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.499 mm at
f/2.23, with a half field of 39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4014 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5229 | 0.717 | 1.515 / 56.55 | element 1, stop, asphere |
| 2 | -89.862389 | 0.04 | air | asphere |
| 3 | 15.692725 | 0.29 | 1.642 / 22.46 | element 2, asphere |
| 4 | 3.936432 | 0.488 | air | asphere |
| 5 | -2.697141 | 0.968 | 1.544 / 56.09 | element 3, asphere |
| 6 | -0.852819 | 0.03 | air | asphere |
| 7 | 90 | 0.6 | 1.515 / 56.55 | element 4, asphere |
| 8 | 0.913606 | 0.277 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1571382 | -1.030087E-02 | -8.288238E-02 | 2.543792E-01 | -6.701041E-01 | 8.13879E-01 | -5.558668E-01 | 1.073077E-01 |
| 2 | -1063.089 | -9.738365E-02 | -2.249637E-01 | -2.624638E-01 | 1.916199E+00 | -3.292123E+00 | 2.574033E+00 | -8.357221E-01 |
| 3 | -881.7809 | -8.268257E-03 | -5.266768E-02 | -1.737835E+00 | 8.257505E+00 | -1.878466E+01 | 2.553742E+01 | -2.056678E+01 |
| 4 | 10.16053 | 6.737801E-02 | 7.460937E-04 | -3.774073E-01 | 1.453412E+00 | -2.444139E+00 | 2.137602E+00 | -7.36519E-01 |
| 5 | 5.975077 | 2.985012E-02 | 2.374905E-02 | -5.711311E-01 | 2.078226E+00 | -4.004345E+00 | 4.945266E+00 | -3.765965E+00 |
| 6 | -6.447877 | -5.955323E-01 | 1.590117E+00 | -3.449292E+00 | 5.226491E+00 | -5.323991E+00 | 3.573399E+00 | -1.497312E+00 |
| 7 | 0 | -4.330723E-01 | 2.910066E-01 | -1.678774E-01 | 5.804297E-02 | -9.712275E-03 | 1.825935E-03 | -1.279563E-03 |
| 8 | -3.628721 | -1.873545E-01 | 1.191542E-01 | -5.178869E-02 | 1.065338E-02 | 5.070161E-04 | -7.535001E-04 | 1.462378E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 8.916153E+00 | -1.593755E+00 |
| 4 | 0 | 0 |
| 5 | 1.57823E+00 | -2.780493E-01 |
| 6 | 3.516998E-01 | -3.52088E-02 |
| 7 | 4.270377E-04 | -4.804801E-05 |
| 8 | -9.673083E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4995 | mm | 0.014 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.908 | mm | 0.0233 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.193 | mm | 0.0655 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.927 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.792 | mm | 0.0143 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4014 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -8.26427): printed -8.193 is at the 555 nm reference
  wavelength while the listed indices are d-line (V=22.46), which gives -8.264.
- **Doubtful value** `ih` (calculated 3.46112): the printed height may be that of the image sensor,
  or a rounded field angle.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
