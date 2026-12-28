# Miniature camera lens, 7 elements, 4.587 mm, f/2.4

- lens: US9348113B2/table-12
- source: US9348113B2
- example: Table 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.587
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.587 mm at
f/2.4, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.30194 | air | stop |
| 2 | 1.67885 | 0.502569 | 1.565 / 58 | element 1, asphere |
| 3 | 12.71698 | 0.05 | air | asphere |
| 4 | 5.38574 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.44192 | 0.21546 | air | asphere |
| 6 | -3.31318 | 0.267964 | 1.514 / 56.8 | element 3, asphere |
| 7 | -2.43029 | 0.05 | air | asphere |
| 8 | 4.17348 | 0.23 | 1.607 / 26.6 | element 4, asphere |
| 9 | 3.34488 | 0.18252 | air | asphere |
| 10 | 7.24726 | 0.204591 | 1.65 / 21.4 | element 5, asphere |
| 11 | 8.96491 | 0.811146 | air | asphere |
| 12 | 57.40191 | 0.530414 | 1.514 / 56.8 | element 6, asphere |
| 13 | -3.5003 | 0.628252 | air | asphere |
| 14 | -2.47689 | 0.447587 | 1.514 / 56.8 | element 7, asphere |
| 15 | 3.38613 | 0.2 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2799 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.19498 | 8.68431E-03 | 2.05199E-03 | 5.46113E-03 | -1.77602E-03 | 0 | 0 |
| 3 | 25.965245 | 2.06667E-02 | -1.55116E-02 | 1.50417E-02 | -6.27543E-03 | 0 | 0 |
| 4 | -24.834588 | -5.42623E-03 | -4.5702E-03 | -1.68343E-02 | 1.30266E-02 | 0 | 0 |
| 5 | -4.835407 | 1.02033E-02 | 1.60935E-02 | -2.02109E-02 | 1.81509E-02 | 0 | 0 |
| 6 | -11.460294 | 9.75389E-02 | -5.86134E-03 | 1.02915E-01 | -4.3346E-02 | 0 | 0 |
| 7 | -14.363279 | 3.11015E-02 | 8.0427E-02 | 1.02785E-02 | 1.56694E-02 | 0 | 0 |
| 8 | -50 | -6.55395E-02 | -9.07258E-03 | -6.6119E-03 | 1.72045E-02 | 0 | 0 |
| 9 | -31.574844 | -7.29455E-02 | -5.96674E-03 | -2.2949E-02 | 2.11657E-02 | 0 | 0 |
| 10 | 9.635245 | 8.8611E-04 | -1.23165E-02 | -6.94666E-03 | 7.53306E-04 | 3.22496E-03 | -1.37062E-03 |
| 11 | 8.366551 | -9.10165E-04 | 5.36757E-03 | -2.66396E-03 | -1.43452E-03 | 8.75091E-04 | -1.5964E-04 |
| 12 | -50 | 3.54135E-02 | -2.75135E-02 | 5.09075E-03 | -9.81173E-04 | 5.64122E-05 | -2.87791E-05 |
| 13 | -22.578376 | 3.89278E-02 | -1.3372E-02 | 3.37191E-04 | 8.08761E-05 | 5.48106E-06 | -2.51294E-06 |
| 14 | -0.421387 | -2.57528E-02 | 4.52341E-03 | 2.25092E-04 | 8.52708E-06 | -5.52365E-06 | 1.10684E-07 |
| 15 | -50 | -3.30133E-02 | 4.61348E-03 | -8.64463E-04 | 3.11316E-05 | 4.27694E-06 | -6.34271E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5869 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3859 | mm | 0.0271 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.1855 | mm | 0.0575 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.1775 | mm | 0.129 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.321 | mm | 0.251 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 56.358 | mm | 0.451 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.4721 | mm | 0.0518 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.7276 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element2` (calculated -7.09135): printed -7.1855, the table's element gives
  -7.091.
- **Doubtful value** `f_element4` (calculated -31.0062): printed -31.321, table gives -31.006.
- **Doubtful value** `f_element5` (calculated 55.5849): printed 56.358, table gives 55.585.
