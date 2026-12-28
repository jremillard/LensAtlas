# Miniature camera lens, 5 elements, 3.79 mm, f/2.6

- lens: US8537472B2/embodiment-8
- source: US8537472B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.6
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2.6, with a
half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 1.79755 | 0.372 | 1.535 / 56.3 | element 1, asphere |
| 3 | 7.066 | 0.806 | air | asphere |
| 4 | -3.3298 | 0.403 | 1.65 / 21.4 | element 2, asphere |
| 5 | 31.9248 | 0.052 | air | asphere |
| 6 | 10.7868 | 0.811 | 1.535 / 56.3 | element 3, asphere |
| 7 | 5.9857 | 0.114 | air | asphere |
| 8 | 4.2352 | 0.945 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.93697 | 0.112 | air | asphere |
| 10 | 10.9254 | 0.592 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.84033 | 0.8 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.94416 | -3.2957E-02 | -1.22638E-02 | -8.96759E-02 | 1.14255E-01 | -1.19058E-01 | -2.57504E-02 |
| 3 | -1 | -3.347E-03 | -5.3667E-03 | -8.14445E-02 | 1.17807E-01 | -1.31257E-01 | -7.23661E-03 |
| 4 | -1.30864 | -9.79826E-02 | -2.52656E-02 | -5.15755E-02 | 5.29263E-02 | -5.93922E-02 | -2.72078E-02 |
| 5 | -13.4346 | -5.78006E-02 | 5.06885E-03 | 1.67625E-02 | -1.39541E-02 | 1.20192E-03 | 1.46934E-03 |
| 6 | -17.5791 | -5.63314E-02 | -6.76234E-04 | 1.8409E-02 | -1.32336E-02 | 3.29351E-03 | 3.34021E-10 |
| 7 | -20 | -9.2815E-02 | -3.03641E-02 | 1.17954E-02 | -4.97812E-04 | -3.00487E-04 | 0 |
| 8 | -8.26463 | -6.04822E-02 | 4.73739E-03 | -1.78551E-02 | 1.53411E-02 | -4.1943E-03 | 3.8555E-04 |
| 9 | -3.7005 | -4.94921E-02 | 3.17806E-02 | -1.18989E-02 | 3.71143E-03 | -3.61935E-04 | -1.46163E-05 |
| 10 | -1 | -5.58739E-02 | 2.35022E-03 | 1.55873E-03 | -2.93231E-04 | 7.59794E-05 | -9.10208E-06 |
| 11 | -4.33575 | -3.59784E-02 | 7.05778E-03 | -1.10303E-03 | 9.88408E-05 | -4.01241E-06 | 1.07318E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.73 | mm | 0.214 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
