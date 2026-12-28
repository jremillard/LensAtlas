# Miniature camera lens, 4 elements, 3.13 mm, f/2.65

- lens: US8576503B2/embodiment-1
- source: US8576503B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.65
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.13 mm at f/2.65, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.109 | air | stop |
| 2 | 1.27368 | 0.498 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.5763 | 0.123 | air | asphere |
| 4 | -42.0875 | 0.279 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.7848 | 0.492 | air | asphere |
| 6 | -1.35495 | 0.37 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.52101 | 0.05 | air | asphere |
| 8 | 1.11956 | 1.027 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.50126 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.802101 | 5.86953E-02 | -1.46725E-01 | 6.88119E-01 | -1.61679E+00 | -1.99874E-09 |
| 3 | -1 | -9.91439E-02 | -8.99089E-01 | 1.54539E+00 | -2.1768E+00 | 3.3095E-10 |
| 4 | -1 | -1.42409E-01 | -1.13682E+00 | 1.97931E+00 | -1.44628E+00 | -1.16482E-09 |
| 5 | 3.24301 | 7.62741E-02 | -6.44947E-01 | 1.39383E+00 | -9.75374E-01 | 4.15705E-01 |
| 6 | -20 | -6.09553E-02 | -6.24716E-02 | -3.83171E-02 | 5.2245E-03 | -1.19973E-01 |
| 7 | 3.36744 | -2.75154E-01 | 4.42943E-01 | -2.82523E-01 | 8.58157E-02 | 1.2667E-02 |
| 8 | -9.81807 | -2.27378E-01 | 1.43656E-01 | -3.85637E-02 | 3.66873E-03 | 0 |
| 9 | -1.84258 | -1.87621E-01 | 8.22161E-02 | -2.74343E-02 | 5.27017E-03 | -4.38663E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
