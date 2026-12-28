# Miniature camera lens, 4 elements, 3.81 mm, f/2.7

- lens: US8314999B1/embodiment-5
- source: US8314999B1
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.7
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.81 mm at f/2.7, with a half field
of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.65505 | 0.489 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.2294 | -0.051 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | -32.5126 | 0.647 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.6674 | 0.709 | air | asphere |
| 6 | 3.3388 | 0.623 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.55991 | 0.213 | air | asphere |
| 8 | 1.07299 | 0.559 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.25813 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.66053 | 1.16596E-01 | -1.86337E-01 | 5.46361E-02 | -3.22587E-01 | 2.07018E-01 | 2.03629E-01 | -2.63352E-01 |
| 2 | -1 | -2.85751E-01 | 2.5876E-01 | -9.61668E-02 | -2.08198E-01 | 1.5427E-01 | 2.88082E-01 | -4.90837E-01 |
| 4 | -1 | -2.00175E-01 | 3.69298E-01 | -4.28393E-02 | 7.68049E-02 | -3.66015E-01 | 1.52527E-01 | 2.26006E-01 |
| 5 | 2.75207 | -1.3375E-02 | 1.50087E-01 | -8.68491E-02 | 6.21774E-02 | 1.99316E-02 | 2.37016E-01 | -3.35059E-01 |
| 6 | 0.942173 | -1.15133E-01 | 8.235E-03 | 6.83916E-03 | -2.2043E-02 | 0 | 0 | 0 |
| 7 | -14.5366 | -8.57289E-02 | 4.17467E-02 | -2.64903E-02 | 1.14233E-03 | 2.48691E-03 | -5.69989E-04 | 0 |
| 8 | -0.949145 | -5.81915E-01 | 4.73618E-01 | -3.34083E-01 | 1.26426E-01 | -2.00403E-02 | 6.71976E-04 | 0 |
| 9 | -0.919058 | -3.65967E-01 | 2.26359E-01 | -1.13255E-01 | 3.10026E-02 | -3.91859E-03 | 1.59004E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.65 | mm | 0.0532 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
