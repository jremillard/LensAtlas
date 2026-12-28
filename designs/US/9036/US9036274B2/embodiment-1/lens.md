# Miniature camera lens, 5 elements, 2.18 mm, f/2

- lens: US9036274B2/embodiment-1
- source: US9036274B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.18 mm at f/2, with a half
field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.609 | 0.34 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.912 | 0.013 | air | asphere |
| 3 | infinity | 0.164 | air | stop |
| 4 | 1.457 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.055 | 0.162 | air | asphere |
| 6 | 8.802 | 0.616 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.76 | 0.126 | air | asphere |
| 8 | -0.439 | 0.257 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.675 | 0.094 | air | asphere |
| 10 | 0.83 | 0.379 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.642 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2875 | -5.4269E-02 | 3.0281E-01 | -1.9318E+00 | 4.7118E+00 | -6.0687E+00 | 8.552E-02 | 0 |
| 2 | -20 | -5.6424E-01 | 7.1024E-01 | 3.2871E-03 | -5.1675E+00 | 6.6674E+00 | -1.2288E-01 | 0 |
| 4 | -12.559 | -7.4566E-01 | -4.2478E-01 | 2.5973E+00 | -5.2031E+00 | 9.2935E-01 | 7.8495E-02 | 0 |
| 5 | -3.2004 | -7.4379E-01 | 2.0183E-01 | 8.0073E-01 | -1.1447E+00 | -2.3008E+00 | 1.0604E+00 | 0 |
| 6 | 2.986 | -1.6656E-01 | -2.0992E-01 | -8.8117E-01 | 1.9848E+00 | 2.8112E+00 | -7.9038E+00 | -1.818E+00 |
| 7 | -0.59868 | 5.4469E-02 | 1.4914E-01 | -4.1067E-01 | -7.4268E-02 | 1.9487E+00 | -1.7428E+00 | 0 |
| 8 | -2.3557 | -2.2674E-01 | -1.2666E-01 | 1.0797E+00 | -2.0186E+00 | 7.0654E-01 | 2.0299E+00 | -1.129E+00 |
| 9 | -0.86486 | 5.8943E-01 | -6.2547E-01 | 2.8591E-01 | 2.2271E-01 | -1.8452E-01 | -1.0034E-01 | 2.3705E-01 |
| 10 | -6.0725 | -2.9264E-01 | -3.4205E-03 | -2.6242E-04 | 4.5147E-02 | -8.6502E-03 | 3.8728E-03 | 0 |
| 11 | -3.7544 | -2.164E-01 | 6.8169E-02 | -2.4778E-02 | 9.3929E-03 | -5.6E-03 | 2.2867E-03 | -1.4254E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.24 | mm | 0.0339 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.32 | mm | 0.0106 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.07 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
