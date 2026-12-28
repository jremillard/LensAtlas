# Miniature camera lens, 4 elements, 1.051 mm, f/2

- lens: US9995906B2/embodiment-4
- source: US9995906B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.051
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.051 mm at
f/2, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.669810073 | 0.191 | 1.573 / 38.2 | element 1, asphere |
| 2 | -1.694569849 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.12676876 | 0.358 | 1.544 / 55.96 | element 2, asphere |
| 5 | -0.629688021 | 0.123 | air | asphere |
| 6 | -0.201258481 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.314767591 | 0.05 | air | asphere |
| 8 | 0.727110794 | 0.232 | 1.544 / 55.96 | element 4, asphere |
| 9 | 1.154880289 | 0.182 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -49.15802 | -5.738999E-01 | -1.336095E+01 | 4.039581E+02 | -6.466776E+03 | 5.593787E+04 | -2.761722E+05 | 7.245452E+05 |
| 2 | -31.12067 | -1.037602E+00 | -2.393805E+01 | 5.903342E+02 | -7.087801E+03 | 2.494263E+04 | 2.17447E+05 | -2.134561E+06 |
| 4 | 12.10931 | -1.459797E+00 | -3.406822E+00 | -2.867812E+01 | -1.114307E+04 | 3.389577E+05 | -4.762853E+06 | 2.912419E+07 |
| 5 | -3.504745 | -4.235469E+00 | 3.071676E+01 | -1.149171E+03 | 1.433968E+04 | -6.733885E+04 | 1.973338E+04 | 5.267012E+05 |
| 6 | -1.234304 | 5.129088E+00 | -4.614026E+01 | -5.644366E+02 | 2.199845E+04 | -2.305958E+05 | 1.179372E+06 | -3.006163E+06 |
| 7 | -1.268723 | 4.997554E+00 | -5.391304E+01 | 4.539269E+02 | -2.161409E+03 | 1.03497E+04 | -5.467184E+04 | 1.681686E+05 |
| 8 | 0.4151791 | 1.443201E+00 | -6.331091E+01 | 7.004725E+02 | -4.961567E+03 | 2.270568E+04 | -6.705898E+04 | 1.168351E+05 |
| 9 | -9.623508 | 7.194431E-01 | -9.09654E+00 | 7.066999E+01 | -3.763093E+02 | 1.099762E+03 | -1.70077E+03 | 1.259258E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.701193E+05 | 1.874252E+01 |
| 2 | 5.176547E+06 | 0 |
| 4 | -5.535295E+07 | 0 |
| 5 | -1.326747E+05 | 0 |
| 6 | 3.050941E+06 | 0 |
| 7 | -1.9066E+05 | 0 |
| 8 | -9.146103E+04 | 0 |
| 9 | -3.228384E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0509 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.517 | mm | 0.0361 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.933 | mm | 0.00746 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.187 | mm | 0.0175 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.019 | mm | 0.0242 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
