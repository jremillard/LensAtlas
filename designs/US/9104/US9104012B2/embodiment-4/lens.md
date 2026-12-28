# Miniature camera lens, 4 elements, 2.86 mm, f/2.25

- lens: US9104012B2/embodiment-4
- source: US9104012B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.25
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.86 mm at f/2.25, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.126 | air | stop |
| 2 | 1.303 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | 70.605 | 0.11 | air | asphere |
| 4 | -5.62 | 0.329 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.51 | 0.325 | air | asphere |
| 6 | -1.632 | 0.356 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.844 | 0.509 | air | asphere |
| 8 | 4.544 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.013 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58901 | 4.5764E-02 | -3.8703E-01 | 1.4401E+00 | -2.5125E+00 | 0 | 0 | 0 |
| 3 | -89.999 | -2.3516E-01 | -7.4819E-01 | 6.9261E-01 | -3.4858E-01 | 0 | 0 | 0 |
| 4 | -68.458 | -3.4366E-01 | -6.8774E-01 | 5.5027E-01 | 1.6438E+00 | -7.2849E-01 | 0 | 0 |
| 5 | 55.303 | 4.2896E-02 | -5.5317E-01 | 1.1682E+00 | -1.2688E+00 | 7.5415E-01 | 0 | 0 |
| 6 | 2.8685 | 2.6161E-01 | -5.9308E-01 | 1.4025E+00 | -3.557E+00 | 6.8595E+00 | -6.7826E+00 | 2.5435E+00 |
| 7 | -2.8397 | -1.0152E-01 | -6.8654E-01 | 3.835E+00 | -1.0602E+01 | 1.6124E+01 | -1.1554E+01 | 3.0585E+00 |
| 8 | 1.5428 | -3.7849E-01 | 1.7687E-01 | 6.9189E-03 | -3.2151E-02 | 1.1843E-02 | -1.8925E-03 | 1.1776E-04 |
| 9 | -5.0722 | -2.4718E-01 | 1.7378E-01 | -9.4553E-02 | 3.3946E-02 | -7.4485E-03 | 8.5556E-04 | -3.4037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.47 | mm | 0.0438 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
