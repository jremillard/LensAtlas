# Miniature camera lens, 7 elements, 4.62 mm, f/7

- lens: US9335513B2/embodiment-3
- source: US9335513B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 7
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
lenses". It has 7 elements and 14 aspheric surfaces. The focal length is 4.62 mm at f/7, with a half
field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.959416 | 1.969 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.815106 | 1.516 | air | asphere |
| 3 | 4.662425 | 0.7 | 1.65 / 21.4 | element 2, asphere |
| 4 | 3.534092 | 0.796 | air | asphere |
| 5 | -21.265512 | 1.011 | 1.535 / 56.3 | element 3, asphere |
| 6 | -5.204419 | 0.086 | air | asphere |
| 7 | infinity | 0.114 | air | stop |
| 8 | -16.236668 | 0.7 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.443969 | 0.246 | air | asphere |
| 10 | 2.318196 | 1.18 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.752174 | 0.15 | air | asphere |
| 12 | 2.878664 | 0.6 | 1.65 / 21.4 | element 6, asphere |
| 13 | 1.288461 | 0.953 | air | asphere |
| 14 | 1.019347 | 1.479 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.253942 | 0.55 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.666904 | 8.49057E-03 | 1.55642E-03 | -3.97804E-04 | 1.86872E-05 | 0 |
| 2 | -0.806674 | 1.09523E-01 | -2.88681E-02 | 2.14788E-03 | -2.92377E-05 | 0 |
| 3 | -5.23609 | 2.46714E-03 | -3.0398E-04 | 2.49245E-04 | 0 | 0 |
| 4 | -19.2745 | -1.31458E-02 | 6.88093E-03 | 7.60282E-04 | 0 | 0 |
| 5 | 49.9999 | -1.00515E-01 | 5.71899E-02 | 2.76976E-02 | -8.92788E-02 | 0 |
| 6 | 3.52522 | -2.66654E-01 | 2.76361E-01 | -1.17633E+00 | 8.57404E-01 | 0 |
| 8 | 50.0018 | -2.59507E-01 | -2.85163E+00 | 2.16117E+01 | -5.6736E+01 | 0 |
| 9 | 5.1339 | -3.23313E-01 | -9.53353E-02 | 1.20016E-01 | -3.26864E-02 | 0 |
| 10 | -8.10958 | -6.85279E-02 | -3.20876E-02 | -3.92679E-02 | -7.43108E-04 | 0 |
| 11 | 36.3378 | -6.44253E-02 | 1.84405E-02 | -1.18612E-02 | -5.29977E-05 | 0 |
| 12 | -50 | -8.26997E-02 | -3.83203E-03 | 1.42459E-03 | -7.24289E-06 | -3.40028E-06 |
| 13 | -17.8511 | -3.97196E-02 | 1.81845E-03 | 1.391E-04 | -3.23522E-05 | 3.0216E-07 |
| 14 | -4.86405 | -3.47272E-03 | -1.83918E-03 | 4.41056E-04 | 0 | 0 |
| 15 | -50 | -2.83377E-02 | 2.74542E-03 | 1.44976E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.92 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.74 | mm | 0.238 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.61 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.41 | mm | 0.0593 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
