# Miniature camera lens, 5 elements, 1.57 mm, f/2.06

- lens: US8908288B2/embodiment-3
- source: US8908288B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.06
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.57 mm at f/2.06, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69 | 0.278 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.669 | 0.177 | air | asphere |
| 3 | infinity | -0.031 | air | stop |
| 4 | 2.044 | 0.363 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.514 | 0.096 | air | asphere |
| 6 | -3.068 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.833 | 0.071 | air | asphere |
| 8 | -2.496 | 0.543 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.518 | 0.03 | air | asphere |
| 10 | 0.786 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.418 | 0.325 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.80191 | 3.5517E-01 | 5.2649E-01 | -3.2531E+00 | 1.1833E+01 | -1.6576E+01 | 0 | 0 |
| 2 | 0.057452 | 1.2097E+00 | -2.5983E+00 | 2.8413E+01 | -8.7768E+01 | 8.5619E+01 | 0 | 0 |
| 4 | 3.5432 | 3.2434E-01 | -7.623E-01 | 3.8097E+00 | -5.7095E+01 | 0 | 0 | 0 |
| 5 | 0.99035 | -1.5771E+00 | 1.3395E+00 | -1.5543E+01 | 4.2709E+01 | 0 | 0 | 0 |
| 6 | 1 | -3.0559E+00 | 4.4098E+00 | -3.9788E+01 | 2.0774E+02 | -2.1499E+02 | 0 | 0 |
| 7 | -41.466 | -9.3263E-01 | 1.7935E+00 | -3.3704E+00 | 0 | 0 | 0 | 0 |
| 8 | 13.397 | 9.1279E-01 | -3.4215E+00 | 1.4653E+01 | -5.1011E+01 | 1.1494E+02 | -1.4209E+02 | 7.2792E+01 |
| 9 | -1.6785 | -3.0707E-01 | -2.477E-01 | 2.2432E+00 | -4.4988E+00 | 4.8248E+00 | 1.6426E+01 | -2.4445E+01 |
| 10 | -3.0485 | -1.3608E+00 | 2.511E+00 | -3.7288E+00 | 3.6723E+00 | -2.2276E+00 | 8.5905E-01 | -1.7474E-01 |
| 11 | -3.1069 | -8.7532E-01 | 1.5484E+00 | -2.1195E+00 | 1.87E+00 | -1.0131E+00 | 3.0609E-01 | -3.963E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 51.45 | mm | 0.412 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
