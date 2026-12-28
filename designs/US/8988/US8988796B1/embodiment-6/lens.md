# Miniature camera lens, 4 elements, 1.27 mm, f/2.1

- lens: US8988796B1/embodiment-6
- source: US8988796B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.27
- f_number: 2.1
- half_field_deg: 44.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.27 mm at f/2.1, with a half field of 44.4 degrees.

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
- Half field: 44.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.393 | 0.28 | 1.544 / 55.9 | element 1, asphere |
| 2 | -16.057 | 0.017 | air | asphere |
| 3 | infinity | 0.044 | air | stop |
| 4 | -30.373 | 0.755 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.468 | 0.121 | air | asphere |
| 6 | -0.246 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | -0.594 | 0.03 | air | asphere |
| 8 | 0.639 | 0.522 | 1.53 / 55.8 | element 4, asphere |
| 9 | 2.521 | 0.4 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.7241 | 2.141E-01 | -2.381E-01 | 2.3555E+01 | -2.5034E+02 | 1.4357E+03 | -4.2381E+03 | 4.9589E+03 |
| 2 | -89.754 | 1.4516E+00 | -1.0826E+01 | 1.9495E+02 | -5.178E+02 | -5.7593E+04 | 9.2351E+05 | -4.2045E+06 |
| 4 | -90 | 1.5168E-01 | 4.8929E+00 | -3.2116E+01 | -2.6801E+03 | 4.6579E+04 | -3.3256E+05 | 9.0327E+05 |
| 5 | -0.75923 | -5.4982E-01 | 2.0791E+00 | 8.2787E-01 | -1.4893E+02 | 1.0534E+03 | -3.0936E+03 | 3.3098E+03 |
| 6 | -0.99704 | 2.9255E+00 | -2.4852E+00 | -5.7718E+01 | 6.7135E+02 | -3.0733E+03 | 6.678E+03 | -5.6393E+03 |
| 7 | -3.7851 | -1.36E+00 | 5.5927E+00 | -1.8755E+01 | 7.3016E+01 | -1.6937E+02 | 1.9522E+02 | -8.6932E+01 |
| 8 | -0.73474 | -1.2133E+00 | 3.0817E+00 | -1.0034E+01 | 1.9498E+01 | -2.1549E+01 | 1.259E+01 | -3.051E+00 |
| 9 | -2.0751 | 1.826E+00 | -5.9653E+00 | 9.6816E+00 | -9.2466E+00 | 5.1894E+00 | -1.576E+00 | 1.9769E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.87 | mm | 0.00696 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
