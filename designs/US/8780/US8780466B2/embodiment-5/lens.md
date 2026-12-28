# Miniature camera lens, 5 elements, 2.2 mm, f/2

- lens: US8780466B2/embodiment-5
- source: US8780466B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2, with a half
field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.458 | 0.358 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.62 | 0.011 | air | asphere |
| 3 | infinity | 0.185 | air | stop |
| 4 | 1.593 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.11 | 0.19 | air | asphere |
| 6 | -43.271 | 0.532 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.836 | 0.185 | air | asphere |
| 8 | -0.409 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.698 | 0.042 | air | asphere |
| 10 | 0.719 | 0.43 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.735 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.72644 | -3.3241E-02 | 2.1518E-01 | -1.6054E+00 | 4.0617E+00 | -6.0687E+00 | 8.5519E-02 | 0 |
| 2 | -19.391 | -4.8673E-01 | 6.0027E-01 | -5.2831E-01 | -4.1805E+00 | 6.6674E+00 | -1.2268E-01 | 0 |
| 4 | -16.533 | -7.1607E-01 | -3.83E-01 | 1.5618E+00 | -3.1631E+00 | 9.2935E-01 | 7.8495E-02 | 0 |
| 5 | -4.0828 | -6.8472E-01 | 3.2696E-01 | 2.5534E-01 | -6.7968E-01 | -2.3008E+00 | 1.0604E+00 | 0 |
| 6 | -20 | -2.1373E-01 | -1.6399E-01 | -6.9907E-01 | 1.7139E+00 | 2.8112E+00 | -7.9038E+00 | -1.818E+00 |
| 7 | -0.48472 | -1.3012E-02 | 6.9519E-02 | -5.5878E-01 | 5.1599E-01 | 2.24E+00 | -1.7428E+00 | 0 |
| 8 | -2.645 | -3.2727E-01 | -2.3715E-01 | 1.2801E+00 | -1.8114E+00 | 6.8576E-01 | 2.0299E+00 | -1.129E+00 |
| 9 | -0.80441 | 5.3536E-01 | -5.7823E-01 | 2.7671E-01 | 2.4119E-01 | -1.8096E-01 | -1.5045E-01 | 2.5046E-01 |
| 10 | -5.2034 | -1.685E-01 | -1.8525E-02 | -8.6422E-03 | 4.1878E-02 | -8.8413E-03 | -2.238E-04 | -3.9248E-04 |
| 11 | -3.7466 | -1.427E-01 | 2.1072E-02 | -1.2835E-02 | 1.2592E-02 | -8.1759E-03 | 2.5449E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.78 | mm | 0.0462 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
