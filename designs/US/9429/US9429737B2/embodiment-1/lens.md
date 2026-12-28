# Miniature camera lens, 6 elements, 3.66 mm, f/2.2

- lens: US9429737B2/embodiment-1
- source: US9429737B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.66 mm at f/2.2, with a half field
of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.183 | air | stop |
| 2 | 1.806 | 0.364 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.036 | 0.1 | air | asphere |
| 4 | 1.28 | 0.316 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.664 | 0.188 | air | asphere |
| 6 | 10.24 | 0.492 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.248 | 0.224 | air | asphere |
| 8 | -0.919 | 0.485 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.345 | 0.035 | air | asphere |
| 10 | 1.323 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.511 | 0.706 | air | asphere |
| 12 | 2.718 | 0.44 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.386 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1741 | -1.1914E-02 | 1.0882E-01 | -1.8078E-01 | 1.7895E-01 | -9.8335E-02 | 0 | 0 |
| 3 | -19.136 | -1.8076E-01 | 3.6402E-01 | -5.6911E-01 | 4.7408E-01 | -2.3496E-01 | 0 | 0 |
| 4 | -6.3851 | -2.1616E-01 | 5.0209E-02 | -4.1204E-02 | -8.6457E-02 | -4.5442E-02 | 0 | 0 |
| 5 | -2.8793 | -1.9319E-01 | -1.8064E-01 | 1.5874E-01 | -5.8E-02 | -2.516E-01 | 2.0208E-01 | 0 |
| 6 | -11.741 | -1.038E-01 | -1.6975E-01 | 8.2887E-02 | -1.9927E-01 | 2.6764E-01 | -5.5201E-02 | 0 |
| 7 | -20 | -2.6263E-01 | -7.315E-02 | 4.7717E-02 | 1.501E-01 | -1.1984E-01 | 6.477E-02 | 0 |
| 8 | -4.9652 | -2.7395E-01 | -1.8043E-01 | 6.7082E-01 | -6.5428E-01 | 3.8321E-01 | -9.0945E-02 | 0 |
| 9 | 0.038701 | -1.11E-01 | 2.7731E-02 | 1.6794E-01 | -2.0155E-01 | 1.0609E-01 | -1.8429E-02 | 0 |
| 10 | -7.5636 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 1.1041 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.7394 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.84 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.91 | mm | 0.0633 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- A16 of surface 12 is missing in Table 2; it is taken from the same row in the later tables.
