# Miniature camera lens, 5 elements, 3.159 mm, f/2.2

- lens: US11372213B2/embodiment-1
- source: US11372213B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.159
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.159 mm at f/2.2, with a half field of 38 degrees.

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
- Half field: 38.001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119 | air | stop in the patent, stop |
| 2 | 1.497 | 0.464 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 8.291 | 0.043 | air | 2 in the patent, asphere |
| 4 | 4.633 | 0.244 | 1.651 / 21.49 | 3 in the patent, element 2, asphere |
| 5 | 2.756 | 0.305 | air | 4 in the patent, asphere |
| 6 | 3.927 | 0.327 | 1.651 / 21.49 | 5 in the patent, element 3, asphere |
| 7 | 2.473 | 0.144 | air | 6 in the patent, asphere |
| 8 | -6.851 | 0.79 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -0.921 | 0.288 | air | 8 in the patent, asphere |
| 10 | 10.22 | 0.409 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 0.928 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.407 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0223129 | -1.03194E-02 | -2.0662E-02 | -6.93726E-01 | 2.8328E+00 | -4.64274E+00 | 1.69424E+00 | 9.35154E-01 |
| 3 | -85.8503 | -5.62879E-01 | 1.31593E+00 | 1.63951E+00 | -1.3142E+01 | 1.98531E+01 | -1.04284E+01 | 1.17706E+00 |
| 4 | 9.61592 | -6.52941E-01 | 1.68509E+00 | 2.61717E+00 | -1.74623E+01 | 2.56712E+01 | -1.16218E+01 | -5.36318E-01 |
| 5 | 0.919844 | -2.95605E-01 | 4.33726E-01 | 3.67286E+00 | -1.45075E+01 | 2.12329E+01 | -1.11985E+01 | 3.41155E-01 |
| 6 | 0.590693 | -5.25082E-01 | 4.15099E-01 | -1.73689E+00 | 8.42999E+00 | -2.03172E+01 | 2.42869E+01 | -1.11642E+01 |
| 7 | 4.31478 | -3.63203E-01 | -1.63326E-01 | 8.70973E-01 | -1.14249E+00 | 4.07853E-01 | 4.15445E-01 | -3.15594E-01 |
| 8 | 12.1539 | 1.2938E-01 | -5.42972E-01 | 1.09461E+00 | -1.13757E+00 | 6.38098E-01 | -1.40127E-01 | -1.07748E-02 |
| 9 | -4.90461 | -3.26853E-01 | 5.17937E-01 | -7.89712E-01 | 9.59166E-01 | -7.19451E-01 | 3.11897E-01 | -5.84683E-02 |
| 10 | -39.8543 | -3.31524E-01 | 6.19532E-02 | 1.8877E-01 | -2.23274E-01 | 1.0187E-01 | -1.70228E-02 | 2.62143E-04 |
| 11 | -5.04832 | -2.32147E-01 | 1.7446E-01 | -9.31801E-02 | 3.12332E-02 | -6.37483E-03 | 7.18408E-04 | -3.38726E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.159 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.279 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.014 | mm | 0.0881 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.259 | mm | 0.0901 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.869 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.937 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.001 deg | 2.492 | mm | 0.0498 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
