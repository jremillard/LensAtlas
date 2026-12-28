# Miniature camera lens, 5 elements, 2.922 mm, f/2.46

- lens: US9341823B2/example-2
- source: US9341823B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.922
- f_number: 2.46
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.922 mm at f/2.46, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 0.99 | 0.436 | 1.544 / 55.57 | element 1, asphere |
| 3 | 31.808 | 0.046 | air | asphere |
| 4 | -6.408 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 4.855 | 0.306 | air | asphere |
| 6 | -9.554 | 0.25 | 1.535 / 55.66 | element 3, asphere |
| 7 | -16.531 | 0.252 | air | asphere |
| 8 | -2.38 | 0.295 | 1.639 / 23.25 | element 4, asphere |
| 9 | -3.3 | 0.08 | air | asphere |
| 10 | 1.17 | 0.536 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.962 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.668E-02 | 2.535E-01 | -1.805E+00 | 3.686E+00 | -4.291E+00 | -4.355E+00 | 0 |
| 3 | 0 | -2.078E-02 | -2.019E+00 | 1.212E+01 | -4.162E+01 | 6.013E+01 | -2.592E+01 | 0 |
| 4 | -321.4 | 9.129E-02 | -1.177E+00 | 1.111E+01 | -4.126E+01 | 6.352E+01 | -2.292E+01 | 0 |
| 5 | 57.22 | 2.085E-01 | 8.319E-01 | -3.094E+00 | 1.259E+01 | -3.13E+01 | 3.811E+01 | 0 |
| 6 | 0 | -2.526E-01 | 9.716E-02 | -1.076E+01 | 7.84E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.616E-01 | -2.462E+00 | 3.4E+00 | 5.652E+00 | -2.508E+01 | 3.183E+01 | -1.423E+01 |
| 8 | -13.87 | 1.44E+00 | -5.21E+00 | 1.058E+01 | -1.624E+01 | 1.681E+01 | -1.028E+01 | 2.704E+00 |
| 9 | 4.805 | 8.554E-01 | -2.044E+00 | 2.379E+00 | -1.758E+00 | 7.895E-01 | -1.795E-01 | 1.317E-02 |
| 10 | -3.196 | -6.706E-01 | 4.49E-01 | -1.855E-01 | 9.505E-02 | -4.493E-02 | 1.156E-02 | -1.16E-03 |
| 11 | -4.785 | -3.564E-01 | 2.815E-01 | -1.992E-01 | 1.107E-01 | -4.082E-02 | 8.227E-03 | -6.671E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.922 | mm | 0.0117 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
