# Miniature camera lens, 6 elements, 5.26 mm, f/2.48

- lens: US10175456B2/embodiment-7
- source: US10175456B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: 2.48
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.26 mm at f/2.48, with a half field of 26 degrees.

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
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.544 | air | stop |
| 2 | 1.317 | 0.753 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.779 | 0.213 | air | asphere |
| 4 | -3.865 | 0.21 | 1.66 / 20.4 | element 2, asphere |
| 5 | 11.292 | 0.162 | air | asphere |
| 6 | 3.162 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.172 | 0.998 | air | asphere |
| 8 | -17.566 | 0.322 | 1.66 / 20.4 | element 4, asphere |
| 9 | -19.156 | 0.197 | air | asphere |
| 10 | -2.887 | 0.255 | 1.544 / 55.9 | element 5, asphere |
| 11 | -12.656 | 0.169 | air | asphere |
| 12 | -21.97 | 0.582 | 1.66 / 20.4 | element 6, asphere |
| 13 | -23.689 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35754 | 1.7909E-02 | 1.1305E-02 | 1.8989E-02 | -2.7339E-02 | 2.2489E-02 | 0 | 0 |
| 3 | 89.342 | 8.1096E-02 | 2.4251E-03 | -1.4362E-01 | 2.6457E-01 | -1.4769E-01 | 0 | 0 |
| 4 | -39.776 | 3.6733E-01 | -5.9482E-01 | 8.4888E-01 | -5.4981E-01 | 1.7131E-02 | 0 | 0 |
| 5 | 34.725 | 3.6829E-01 | -3.6692E-01 | 2.7526E-01 | 1.3393E+00 | -1.5177E+00 | 0 | 0 |
| 6 | -85.339 | 8.6368E-02 | -4.9638E-01 | 1.287E+00 | -4.5984E-01 | -3.7319E-01 | 0 | 0 |
| 7 | 1.053 | -1.6038E-01 | 3.2278E-01 | -4.209E-01 | 9.3938E-01 | -6.7259E-01 | 0 | 0 |
| 8 | -77.39 | -2.6131E-01 | 2.6717E-01 | -4.1388E-01 | 1.5677E-01 | 8.1784E-02 | -4.4393E-02 | 0 |
| 9 | -84.715 | -3.568E-01 | 4.6818E-01 | -5.0231E-01 | 2.7115E-01 | -6.0668E-02 | 3.8197E-03 | 0 |
| 10 | -11.024 | -2.5814E-01 | 2.3451E-01 | -4.1439E-02 | -4.4305E-02 | 2.2604E-02 | -2.9916E-03 | 0 |
| 11 | -35.923 | -3.4436E-02 | -3.6711E-02 | 5.7025E-02 | -3.0305E-02 | 6.7709E-03 | -5.4507E-04 | 0 |
| 12 | 65.069 | -1.5151E-01 | 1.6326E-01 | -1.0905E-01 | 3.3707E-02 | -4.4464E-03 | 2.1346E-04 | -6.5025E-06 |
| 13 | -89.463 | -1.8318E-01 | 1.6295E-01 | -8.8687E-02 | 2.862E-02 | -6.2101E-03 | 8.4978E-04 | -5.1037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 196.21 | mm | 1.57 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -348.86 | mm | 2.79 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -530.02 | mm | 4.24 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
