# Miniature camera lens, 4 elements, 1.21 mm, f/1.62

- lens: US8804252B2/embodiment-1
- source: US8804252B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.21
- f_number: 1.62
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.21 mm at f/1.62, with a
half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop |
| 2 | 0.86991 | 0.34 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.1839 | 0.03 | air | asphere |
| 4 | -100 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.98489 | 0.106 | air | asphere |
| 6 | -0.76239 | 0.3 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.45954 | 0.03 | air | asphere |
| 8 | 0.87238 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.56901 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.82114 | 6.74537E-01 | 3.6581E-01 | 1.56708E+00 | 1.96552E+01 | 0 | 0 | 0 |
| 3 | -55.9563 | 9.81525E-01 | -5.73615E+00 | -4.02782E+01 | 4.58717E+02 | 0 | 0 | 0 |
| 4 | 1 | 2.71228E+00 | -5.17046E+01 | 2.41815E+02 | -9.08459E+02 | 3.59382E+03 | 0 | 0 |
| 5 | 3.34902 | -1.15328E+00 | -1.8534E+01 | -8.88664E+01 | 1.00746E+03 | -1.68617E+03 | 0 | 0 |
| 6 | -8.29483 | 1.28317E+00 | -2.69364E+00 | 7.47724E+01 | -6.28048E+02 | 3.13139E+03 | 6.39396E+02 | -2.72698E+04 |
| 7 | -4.65407 | -2.59145E+00 | 2.52062E+01 | -4.33401E+01 | 2.27496E+02 | 1.86913E+03 | -4.70831E+03 | -2.80831E+04 |
| 8 | -3.33136 | -3.01225E+00 | 1.25806E+01 | -3.21488E+01 | 2.19236E+02 | -1.95122E+03 | 8.78897E+03 | -1.5114E+04 |
| 9 | -4.42126 | -3.6938E+00 | 1.70322E+01 | -5.64936E+01 | 6.13411E+01 | 2.10344E+02 | -6.53078E+02 | 3.61874E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
