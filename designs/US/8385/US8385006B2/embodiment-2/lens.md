# Miniature camera lens, 6 elements, 3.86 mm, f/2.8

- lens: US8385006B2/embodiment-2
- source: US8385006B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.8
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.86 mm at f/2.8, with a
half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.093 | air | stop |
| 2 | 1.65159 | 0.444 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.7235 | 0.136 | air | asphere |
| 4 | -5.9316 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 12.0121 | 0.09 | air | asphere |
| 6 | 1.92599 | 0.283 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.28222 | 0.633 | air | asphere |
| 8 | -1.77702 | 0.511 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.19214 | 0.057 | air | asphere |
| 10 | 3.4745 | 0.344 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.66396 | 0.329 | air | asphere |
| 12 | 1.1886 | 0.491 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.02568 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3327 | -7.85373E-03 | 7.31073E-03 | -2.20177E-01 | 2.79474E-01 | -5.23152E-01 | 4.0985E-01 | -1.59291E-01 |
| 3 | -1 | -1.28677E-01 | -4.82706E-02 | -2.60324E-01 | 8.55972E-01 | -1.07352E+00 | -3.41665E-01 | 1.15796E+00 |
| 4 | -10 | 1.04817E-01 | -9.02634E-02 | 1.78923E-01 | -2.5945E-01 | 2.19885E-01 | 2.09379E-01 | -1.66574E-01 |
| 5 | -1 | 1.6589E-01 | -1.54308E-02 | 5.57066E-02 | 1.0499E-02 | -1.04721E-01 | 1.36113E-01 | -1.46176E-02 |
| 6 | -1.29262 | -8.17675E-02 | -1.8169E-02 | -1.07739E-02 | 1.48959E-02 | 5.53488E-03 | -2.81837E-08 | 0 |
| 7 | -1.09322 | -3.27659E-02 | -3.84875E-02 | -6.41439E-03 | 1.48897E-02 | 1.34841E-03 | -1.52594E-03 | 0 |
| 8 | -1.75889 | -9.75451E-02 | 8.22654E-02 | -1.12449E-01 | 8.24219E-02 | -7.49772E-03 | -1.61432E-02 | 2.49426E-03 |
| 9 | -1.36744 | -3.8429E-02 | 2.50924E-02 | -3.24423E-02 | 1.03709E-02 | 7.64481E-03 | 2.34446E-03 | -2.77081E-03 |
| 10 | -4.3785 | -2.95037E-02 | 5.7521E-03 | -4.01662E-03 | 9.85076E-04 | 1.69675E-05 | -4.99459E-05 | 4.8571E-06 |
| 11 | -9.94436 | -3.44326E-03 | -5.53589E-03 | 2.16183E-04 | 1.76276E-04 | 2.49445E-06 | -1.10618E-05 | 1.29914E-06 |
| 12 | -7.49068 | -6.32326E-02 | 7.8431E-03 | -2.20731E-04 | 0 | 0 | 0 | 0 |
| 13 | -5.8152 | -4.14803E-02 | 1.9614E-03 | -9.00605E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.72 | mm | 0.142 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.89 | mm | 0.0471 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 321.46 | mm | 2.57 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
