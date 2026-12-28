# Miniature camera lens, 4 elements, 2.97 mm, f/2.6

- lens: US8405919B2/embodiment-2
- source: US8405919B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 2.6
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.97 mm at f/2.6, with a half field
of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.116 | air | stop |
| 2 | 1.24283 | 0.339 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.0731 | 0.404 | air | asphere |
| 4 | 4.2626 | 0.234 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.40556 | 0.394 | air | asphere |
| 6 | -2.56755 | 0.574 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.5223 | 0.04 | air | asphere |
| 8 | 1.8997 | 0.241 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.44928 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.464729 | 2.4682E-02 | -3.35304E-02 | 1.57375E-01 | -4.52684E-01 | -8.64164E-02 | 0 |
| 3 | -1 | -5.11805E-02 | -1.23657E-01 | 3.70396E-02 | -2.30579E-01 | -7.48167E-01 | 0 |
| 4 | -1 | -4.18851E-01 | -1.0669E-01 | -2.38094E-01 | -3.20555E-01 | 6.41982E-01 | 1.51967E-01 |
| 5 | -1 | -2.47124E-01 | -7.20515E-02 | 5.74152E-02 | -3.36773E-02 | -1.2159E-01 | 5.28413E-01 |
| 6 | -8.7539 | 1.28767E-01 | -9.46741E-02 | 1.19782E-01 | -2.12502E-01 | 9.27289E-02 | 0 |
| 7 | -4.76257 | -1.6492E-01 | 1.57713E-01 | 7.06963E-02 | -8.2683E-02 | 1.16225E-02 | 0 |
| 8 | -5.2193 | -2.67574E-01 | 1.10601E-01 | -1.70623E-02 | -1.17143E-03 | 1.50185E-03 | -3.83819E-04 |
| 9 | -5.22747 | -1.72407E-01 | 7.3646E-02 | -2.64292E-02 | 4.80165E-03 | -3.15488E-04 | -2.53003E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.62 | mm | 0.085 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
