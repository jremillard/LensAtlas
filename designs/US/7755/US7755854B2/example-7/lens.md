# Miniature camera lens, 4 elements, 5.7 mm, f/2.88

- lens: US7755854B2/example-7
- source: US7755854B2
- example: Example 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.88
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 5.7 mm at f/2.88, with a half field of 31.8 degrees.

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
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.848 | 1.14 | 1.48749 / 70.2 | element 1, asphere |
| 3 | -95.262 | 0.07 | air | asphere |
| 4 | 5.46 | 0.4 | 1.80518 / 25.4 | element 2, asphere |
| 5 | 2.713 | 0.92 | air | asphere |
| 6 | -4.199 | 1.1 | 1.58144 / 40.7 | element 3, asphere |
| 7 | -1.479 | 0.32 | air | asphere |
| 8 | -7.764 | 0.65 | 1.65844 / 50.9 | element 4, asphere |
| 9 | 2.299 | 0.8 | air | asphere |
| 10 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.675212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.57963 | 9.623E-03 | 1.9383E-03 | -1.2265E-03 | 0 | 0 |
| 3 | 30 | -1.2157E-02 | -2.2137E-02 | 7.6278E-03 | 0 | 0 |
| 4 | 1.6854 | -1.919E-02 | -2.8386E-02 | 1.4211E-02 | 0 | 0 |
| 5 | 3.3087 | -1.4988E-02 | -2.1312E-02 | 8.5266E-03 | 2.4378E-04 | 0 |
| 6 | 6.8376 | 1.5303E-02 | -2.1428E-02 | 1.2302E-02 | -3.4621E-03 | 0 |
| 7 | -4.166 | -3.7059E-02 | 8.5494E-03 | -2.7896E-03 | 1.6277E-03 | -2.6575E-04 |
| 8 | 3.5029 | -5.377E-02 | 9.6295E-03 | 9.4074E-04 | -3.1205E-04 | 1.8359E-05 |
| 9 | -15.717 | -4.7803E-02 | 9.9122E-03 | -1.5566E-03 | 1.337E-04 | -4.618E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.67 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.8 deg | 3.565 | mm | 0.0713 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
