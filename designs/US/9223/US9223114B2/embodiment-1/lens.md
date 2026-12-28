# Miniature camera lens, 5 elements, 3.33 mm, f/2.04

- lens: US9223114B2/embodiment-1
- source: US9223114B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.04
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.33 mm at f/2.04, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.586 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.275 | 0.208 | air | asphere |
| 4 | 4.022 | 0.359 | 1.544 / 55.9 | element 2, asphere |
| 5 | 11.552 | 0.05 | air | asphere |
| 6 | 3.971 | 0.344 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.103 | 0.498 | air | asphere |
| 8 | -1.409 | 0.64 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.722 | 0.03 | air | asphere |
| 10 | 3.073 | 0.586 | 1.64 / 23.3 | element 5, asphere |
| 11 | 0.915 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5588 | 7.8195E-03 | 7.4731E-01 | -3.8195E+00 | 8.8762E+00 | -1.014E+01 | 4.4155E+00 | 0 |
| 3 | -0.62411 | -8.5375E-02 | 7.502E-02 | -1.197E+00 | 2.5136E+00 | -3.0208E+00 | 1.5649E+00 | 0 |
| 4 | -53.221 | 3.2756E-02 | -4.0936E-01 | 6.6153E-01 | -2.5465E+00 | 3.8917E+00 | -1.6682E+00 | 0 |
| 5 | -1 | -3.5685E-01 | -8.3747E-01 | 5.8941E+00 | -1.9467E+01 | 3.5122E+01 | -3.0856E+01 | 1.0364E+01 |
| 6 | -16.869 | -4.1969E-01 | 2.5113E-01 | -7.7146E-01 | 2.0137E+00 | -1.4137E+00 | 5.749E-02 | -5.1326E-02 |
| 7 | 1.0373 | -6.1095E-02 | -1.2725E-01 | 3.6719E-01 | -4.9184E-01 | 4.2197E-01 | -2.1912E-01 | 4.836E-02 |
| 8 | -1.3412 | 7.5191E-03 | -2.272E-01 | 5.4957E-01 | -4.3724E-01 | 1.3973E-01 | 2.0262E-02 | -2.1087E-02 |
| 9 | -1.8997 | 8.9705E-02 | -4.3772E-01 | 6.5161E-01 | -5.8677E-01 | 3.9083E-01 | -1.5054E-01 | 2.3028E-02 |
| 10 | 0.51963 | -9.8671E-02 | 4.9581E-02 | -2.0483E-02 | 5.5017E-03 | -9.0968E-04 | 8.1938E-05 | -3.1678E-06 |
| 11 | -7.11 | -4.266E-02 | 1.6306E-02 | -4.1897E-03 | 5.4025E-04 | -1.0303E-05 | -4.9109E-06 | 3.7124E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.97 | mm | 0.0638 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.15 | mm | 0.0892 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 95.78 | mm | 0.766 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
