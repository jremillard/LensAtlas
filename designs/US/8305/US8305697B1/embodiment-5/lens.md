# Miniature camera lens, 5 elements, 3.83 mm, f/2.6

- lens: US8305697B1/embodiment-5
- source: US8305697B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.6
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.83 mm at f/2.6, with a
half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63876 | 0.542 | 1.535 / 56.3 | element 1, asphere |
| 2 | -14.3155 | 0.03 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | 9.418 | 0.26 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.49188 | 0.417 | air | asphere |
| 6 | -6.9747 | 0.571 | 1.614 / 25.6 | element 3, asphere |
| 7 | 12.7462 | 0.127 | air | asphere |
| 8 | -5.6159 | 0.794 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.84433 | 0.315 | air | asphere |
| 10 | -8.3293 | 0.32 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.33367 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.0872 | 1.61907E-01 | -1.37289E-01 | 1.08941E-01 | -8.98894E-02 | 1.10316E-02 | -1.48108E-02 |
| 2 | -50 | -2.10926E-03 | 6.29557E-03 | -1.04746E-01 | 1.08954E-01 | -1.75572E-01 | 1.3989E-01 |
| 4 | -20.2789 | 2.2278E-02 | 6.00484E-02 | 1.85307E-02 | -2.35782E-01 | 2.9689E-01 | -1.08148E-01 |
| 5 | -1.99658 | 1.27072E-02 | 1.43442E-01 | -1.91021E-01 | 3.64091E-01 | -4.43251E-01 | 2.52243E-01 |
| 6 | -35.0938 | -1.90845E-01 | -3.88125E-02 | 1.03393E-01 | -3.18922E-02 | -1.32735E-02 | 0 |
| 7 | 1 | -1.1362E-01 | -3.68064E-02 | 7.17456E-02 | -4.13838E-02 | 1.03709E-02 | 0 |
| 8 | 14.0117 | -5.0889E-02 | 1.38031E-01 | -1.60085E-01 | 1.3367E-01 | -6.47694E-02 | 1.28206E-02 |
| 9 | -3.04685 | -1.1235E-01 | 1.39078E-01 | -6.90648E-02 | 2.92272E-02 | -1.08663E-02 | 1.77785E-03 |
| 10 | 1 | 9.03998E-02 | -5.07923E-02 | 1.01822E-02 | -4.51417E-04 | -9.07255E-05 | 8.87198E-06 |
| 11 | -9.82505 | -1.83921E-02 | 5.21109E-03 | -3.78711E-03 | 8.89284E-04 | -9.4007E-05 | 4.11428E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.29 | mm | 0.0423 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.26 | mm | 0.0581 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
