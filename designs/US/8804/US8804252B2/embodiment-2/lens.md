# Miniature camera lens, 4 elements, 1.2 mm, f/1.62

- lens: US8804252B2/embodiment-2
- source: US8804252B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 1.62
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.2 mm at f/1.62, with a
half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 0.89192 | 0.351 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.22114 | 0.03 | air | asphere |
| 4 | 16.7588 | 0.2 | 1.633 / 23.4 | element 2, asphere |
| 5 | 0.95257 | 0.108 | air | asphere |
| 6 | -0.74986 | 0.281 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.55041 | 0.03 | air | asphere |
| 8 | 0.64702 | 0.25 | 1.543 / 56.5 | element 4, asphere |
| 9 | 0.57896 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6406 | 7.09529E-01 | 8.13531E-01 | -1.18334E+01 | 4.62463E+01 | 0 | 0 | 0 |
| 3 | -58.8785 | 2.854E-01 | -3.34238E+00 | -5.95591E+01 | 4.1753E+02 | 0 | 0 | 0 |
| 4 | -90 | 1.97301E+00 | -5.11382E+01 | 2.48955E+02 | -9.10502E+02 | 3.0402E+03 | 0 | 0 |
| 5 | 2.65003 | -9.66871E-01 | -2.04165E+01 | -7.61802E+01 | 9.33548E+02 | -1.94303E+03 | 0 | 0 |
| 6 | -11.658 | 1.44851E+00 | -3.08664E+00 | 5.19175E+01 | -6.42607E+02 | 2.99508E+03 | 1.80029E+03 | -2.77842E+04 |
| 7 | -3.9321 | -2.27529E+00 | 2.5637E+01 | -6.44363E+01 | 1.57352E+02 | 2.22576E+03 | -5.61531E+03 | -2.13467E+04 |
| 8 | -8.84492 | -1.50818E+00 | 4.84672E+00 | -3.4509E+01 | 2.7411E+02 | -1.85256E+03 | 7.73724E+03 | -1.42535E+04 |
| 9 | -0.992197 | -4.6147E+00 | 1.62681E+01 | -5.15273E+01 | 4.77502E+01 | 2.5875E+02 | -8.80357E+02 | 6.88423E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 34.54 | mm | 0.276 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
