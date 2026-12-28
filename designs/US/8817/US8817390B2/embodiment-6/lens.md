# Miniature camera lens, 4 elements, 2.121 mm, f/2.41

- lens: US8817390B2/embodiment-6
- source: US8817390B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.121
- f_number: 2.41
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.121 mm at f/2.41, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.00776751 | air | stop in the patent, stop |
| 2 | 1.469 | 0.542 | 1.534622 / 56.1603 | 1 in the patent, element 1, asphere |
| 3 | -1.3409 | 0.155 | air | 2 in the patent, asphere |
| 4 | -0.8873 | 0.27 | 1.61422 / 25.5765 | 3 in the patent, element 2, asphere |
| 5 | -11.4478 | 0.127 | air | 4 in the patent, asphere |
| 6 | -4.8349 | 0.552 | 1.544135 / 55.9763 | 5 in the patent, element 3, asphere |
| 7 | -0.4297 | 0.02 | air | 6 in the patent, asphere |
| 8 | -5.4294 | 0.329 | 1.534622 / 56.1603 | 7 in the patent, element 4, asphere |
| 9 | 0.5369 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.514798 / 54.1983 | 9 in the patent |
| 11 | infinity | 0.4077 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2 | -2.873E-01 | 2.697E+00 | -3.011E+01 | 1.165E+02 | -2.258E+02 | 0 | 0 |
| 3 | -2.55 | -8.582E-01 | -3.02E-01 | 8.824E-01 | -3.917E+00 | -4.25E+00 | 0 | 0 |
| 4 | 0.01 | -4.147E-01 | -4.136E+00 | 3.707E+01 | -1.071E+02 | 1.218E+02 | 0 | 0 |
| 5 | -390 | -2.207E-01 | 1.19E+00 | -1.235E+01 | 4.705E+01 | -7.913E+01 | 5.133E+01 | 0 |
| 6 | -155 | -8.23E-02 | 1.543E+00 | -1.018E+01 | 2.321E+01 | -2.487E+01 | 1.277E+01 | -4.992E-01 |
| 7 | -3.9 | -7.161E-01 | 2.924E+00 | -6.898E+00 | 1.146E+01 | -9.341E+00 | -3.481E-01 | 4.531E+00 |
| 8 | 0 | 1.02E-01 | -1.271E+00 | 2.453E+00 | -1.681E+00 | 0 | 0 | 0 |
| 9 | -7.7 | -4.491E-01 | 7.841E-01 | -1.53E+00 | 2.141E+00 | -1.815E+00 | 8.12E-01 | -1.503E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.121 | mm | 0.00848 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.399 | mm | 0.0112 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.567 | mm | 0.0125 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.826 | mm | 0.00661 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.892 | mm | 0.00714 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 1.61 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -1.58136): printed radii and index give -1.581, not
  -1.567 (an index of about 1.620 would).
- **Doubtful value** `ih` (calculated 1.5668): the printed height is that without distortion.
