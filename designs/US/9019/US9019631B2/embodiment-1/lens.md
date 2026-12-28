# Miniature camera lens, 2 elements, 2.93 mm, f/2.7

- lens: US9019631B2/embodiment-1
- source: US9019631B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.7
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 2.93 mm at f/2.7, with a half field of
30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.098 | air | stop |
| 2 | 1.169 | 0.617 | 1.535 / 56.3 | element 1, asphere |
| 3 | 31.25 | 0.542 | air | asphere |
| 4 | -4.906 | 1.426 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.528 | 0.3 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.414 | -9.7597E-02 | 1.6556E+00 | -1.0401E+01 | 2.7814E+01 | -3.0023E+01 | 0 |
| 3 | -1 | -1.315E-01 | -8.936E-01 | 1.7536E+00 | -3.3903E+00 | 1.1591E+00 | 0 |
| 4 | -15.582 | -4.6681E-01 | 5.5022E-01 | -7.5208E+00 | 2.5377E+01 | -4.1918E+01 | 0 |
| 5 | -30 | -1.2441E-01 | 1.6275E-01 | -2.2289E-01 | 1.675E-01 | -6.8098E-02 | 1.1267E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
