# Miniature camera lens, 5 elements, 4.1 mm, f/3.2

- lens: US8576498B2/table-7
- source: US8576498B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 3.2
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.1 mm at f/3.2, with a half field of
30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.219824 | 0.619 | 1.535 / 56.3 | element 1, asphere |
| 2 | -9.98992 | 0.07 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 3.679708 | 0.357 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.622461 | 0.268 | air | asphere |
| 6 | -5.04081 | 0.807 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.556671 | 0.349 | air | asphere |
| 8 | 77.297128 | 0.53 | 1.607 / 26.6 | element 4, asphere |
| 9 | 10.732372 | 0.511 | air | asphere |
| 10 | 5.829793 | 0.723 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.768374 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.791025 | 1.34657E-02 | 7.45839E-03 | -7.47106E-03 | 2.81792E-02 | -3.08611E-02 | 0 | 0 |
| 2 | -15.0116 | 1.76163E-02 | 2.19128E-02 | -3.53591E-02 | -1.74561E-01 | 1.86779E-01 | 0 | 0 |
| 4 | -7.16942 | -1.35595E-01 | 7.08881E-02 | -1.58784E-01 | -9.92414E-03 | 1.20118E-01 | 0 | 0 |
| 5 | -0.164789 | -1.78184E-01 | 4.92893E-02 | -5.13263E-02 | -6.0892E-02 | 2.05433E-01 | 0 | 0 |
| 6 | 19.8014 | -7.40688E-02 | -2.79222E-01 | 7.5058E-01 | -2.12005E+00 | 1.61812E+00 | 0 | 0 |
| 7 | -1.26265 | -1.31007E-01 | -7.18821E-02 | 1.7044E-02 | 6.40928E-03 | -5.28925E-02 | 0 | 0 |
| 8 | 991.108 | -4.50178E-02 | -6.79386E-02 | 7.61836E-02 | -2.12865E-02 | -1.29945E-02 | 7.4429E-03 | 0 |
| 9 | 24.2641 | -3.16168E-02 | -3.81724E-02 | 7.30484E-02 | -4.61711E-02 | 1.24453E-02 | -1.04168E-03 | 0 |
| 10 | -4.58094 | -2.36609E-01 | 4.0947E-02 | 1.58387E-02 | -4.42085E-03 | -2.56142E-03 | -3.45591E-04 | 1.90146E-04 |
| 11 | -6.2267 | -1.11104E-01 | 3.32119E-02 | -6.85371E-03 | 4.05067E-04 | 4.5424E-05 | -1.19253E-05 | 4.9612E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.58 | mm | 0.165 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
