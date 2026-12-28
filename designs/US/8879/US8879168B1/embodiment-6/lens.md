# Miniature camera lens, 4 elements, 1.24 mm, f/2.25

- lens: US8879168B1/embodiment-6
- source: US8879168B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- f_number: 2.25
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.24 mm at f/2.25, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.012 | air | stop |
| 2 | 2.051 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | -0.748 | 0.057 | air | asphere |
| 4 | -2.316 | 0.18 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.518 | 0.117 | air | asphere |
| 6 | -0.61 | 0.4 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.396 | 0.05 | air | asphere |
| 8 | 0.865 | 0.263 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.44 | 0.35 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.034 | -6.8367E-01 | -3.6059E+00 | 1.819E+01 | -5.2547E+02 | 0 | 0 | 0 |
| 3 | -22.871 | -8.5271E+00 | 5.9E+01 | -2.7152E+02 | 4.0324E+02 | 0 | 0 | 0 |
| 4 | -36.193 | -4.9048E+00 | -1.0645E+01 | 3.965E+02 | -2.9427E+03 | 7.2078E+03 | 1.4279E-06 | 0 |
| 5 | -3.6316 | -2.3696E+00 | 1.0537E+01 | -5.0223E+01 | 9.1365E+01 | 0 | 0 | 0 |
| 6 | -1.8155 | -1.191E+00 | 3.072E+01 | -2.3938E+02 | 1.0917E+03 | -2.6764E+03 | 3.2578E+03 | -1.5259E+03 |
| 7 | -1.447 | -9.5195E-01 | 1.0847E+01 | -6.8035E+01 | 2.5918E+02 | -4.0464E+02 | 2.1115E+02 | 0 |
| 8 | -18.86 | 5.4425E-01 | -8.6384E+00 | 3.635E+01 | -8.3214E+01 | 9.8023E+01 | -5.6062E+01 | 1.2328E+01 |
| 9 | -3.5665 | -1.2959E+00 | 3.1408E+00 | -4.8923E+00 | 4.0416E+00 | -1.709E+00 | 3.5197E-01 | -2.8045E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.06 | mm | 0.00848 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
