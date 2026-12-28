# Miniature camera lens, 5 elements, 3.77 mm, f/2.6

- lens: US8804253B2/embodiment-2
- source: US8804253B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.6
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.6, with a half field of 36.7
degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69157 | 0.449 | 1.544 / 55.9 | element 1, asphere |
| 2 | -15.704 | -0.041 | air | asphere |
| 3 | infinity | 0.091 | air | stop |
| 4 | -6.4463 | 0.265 | 1.607 / 26.6 | element 2, asphere |
| 5 | 3.9978 | 0.161 | air | asphere |
| 6 | 1.33266 | 0.279 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.56343 | 0.616 | air | asphere |
| 8 | 9.6376 | 0.429 | 1.544 / 55.9 | element 4, asphere |
| 9 | -11.9732 | 0.549 | air | asphere |
| 10 | 2.70568 | 0.603 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.45969 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.09185 | -1.32003E-02 | -5.72652E-02 | -2.822E-01 | 2.24837E-01 | -2.15313E-01 | 1.9433E-01 |
| 2 | -1 | -2.18025E-01 | -6.64144E-02 | 6.65974E-01 | -1.1585E+00 | 6.98436E-01 | -5.12475E-06 |
| 4 | -3.0377 | 1.3115E-01 | -6.6709E-02 | 3.92497E-01 | -2.26475E-01 | 1.35838E-02 | 0 |
| 5 | -14.9912 | 2.33486E-01 | -1.05388E-02 | -1.32784E-01 | 1.30429E-01 | 6.09018E-02 | 0 |
| 6 | -1 | -1.28268E-01 | 1.41129E-01 | -1.2368E-01 | 3.91273E-02 | 3.83758E-03 | 0 |
| 7 | -2.28878 | -4.01644E-02 | 5.21506E-02 | -3.09398E-02 | -9.77103E-03 | 2.9153E-03 | 5.90981E-03 |
| 8 | -1 | -3.20094E-02 | 1.87395E-02 | -1.33942E-01 | 1.10591E-01 | -2.29721E-02 | -1.13837E-02 |
| 9 | 10 | -4.18269E-02 | 1.13696E-02 | -3.20276E-02 | 1.62153E-02 | 1.47472E-03 | -1.56983E-03 |
| 10 | -1 | -2.14203E-01 | 3.26143E-03 | 2.29132E-02 | -3.61726E-03 | -2.12319E-04 | 3.45652E-05 |
| 11 | -1 | -2.01317E-01 | 5.69734E-02 | -1.54767E-02 | 3.16374E-03 | -4.28025E-04 | 2.6894E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.64 | mm | 0.0931 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.88 | mm | 0.079 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.02 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
