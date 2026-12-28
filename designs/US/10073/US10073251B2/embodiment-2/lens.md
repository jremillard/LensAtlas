# Miniature camera lens, 6 elements, 3.87 mm, f/1.9

- lens: US10073251B2/embodiment-2
- source: US10073251B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 1.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.87 mm at f/1.9, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.111 | 0.595 | 1.545 / 56 | element 1, asphere |
| 2 | -100 | 0.032 | air | asphere |
| 3 | 21.622 | 0.23 | 1.671 / 19.5 | element 2, asphere |
| 4 | 6.368 | 0.072 | air | asphere |
| 5 | infinity | 0.536 | air | stop |
| 6 | 5.378 | 0.245 | 1.671 / 19.5 | element 3, asphere |
| 7 | 3.749 | 0.24 | air | asphere |
| 8 | -5.88 | 0.666 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.838 | 0.048 | air | asphere |
| 10 | 1.424 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.543 | 0.633 | air | asphere |
| 12 | 2.322 | 0.374 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.146 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.43171 | -1.0347E-02 | 2.6489E-02 | -7.7821E-02 | 8.9421E-02 | -5.3821E-02 | 1.1429E-02 | 0 |
| 2 | 82.259 | -1.9239E-01 | 4.4518E-01 | -5.4981E-01 | 3.7294E-01 | -1.3619E-01 | 2.0821E-02 | 0 |
| 3 | 90 | -2.3892E-01 | 5.4012E-01 | -6.6101E-01 | 4.4087E-01 | -1.4274E-01 | 1.6434E-02 | 0 |
| 4 | -11.389 | -1.1218E-01 | 1.8302E-01 | -2.4028E-01 | 1.6227E-01 | -4.2203E-02 | 0 | 0 |
| 6 | 6.813 | -1.9182E-01 | -7.8786E-03 | -2.2833E-02 | 4.4627E-02 | 0 | 0 | 0 |
| 7 | 0.51771 | -1.3551E-01 | -1.647E-02 | -2.2735E-02 | 5.5756E-02 | -1.3457E-02 | 0 | 0 |
| 8 | -58.196 | -2.8944E-03 | 3.7588E-02 | -1.7723E-01 | 1.585E-01 | -4.1842E-02 | 0 | 0 |
| 9 | 8.0948 | -2.622E-01 | 2.5516E-01 | -1.7212E-01 | 5.8397E-02 | -5.5092E-04 | -2.3218E-03 | 0 |
| 10 | -6.3804 | 1.4704E-01 | -2.247E-01 | 1.0122E-01 | -2.6783E-02 | 4.4235E-03 | -3.2867E-04 | 0 |
| 11 | -0.7186 | 2.507E-01 | -4.0515E-01 | 2.6096E-01 | -1.018E-01 | 2.4075E-02 | -3.1218E-03 | 1.6861E-04 |
| 12 | 0 | -4.0021E-01 | 1.8236E-01 | -5.0558E-02 | 9.328E-03 | -1.2252E-03 | 1.069E-04 | -5.1665E-06 |
| 13 | -3.872 | -2.2868E-01 | 1.4095E-01 | -6.6651E-02 | 2.0528E-02 | -3.6859E-03 | 3.4626E-04 | -1.3116E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.54 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.63 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 40.97 | mm | 0.328 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.41 | mm | 0.0433 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
