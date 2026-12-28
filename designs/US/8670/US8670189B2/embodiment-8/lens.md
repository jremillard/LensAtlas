# Miniature camera lens, 4 elements, 2.76 mm, f/2.45

- lens: US8670189B2/embodiment-8
- source: US8670189B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.45
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.76 mm at f/2.45, with a
half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.18993 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.4361 | 0.071 | air | asphere |
| 4 | -14.8603 | 0.285 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.2262 | 0.403 | air | asphere |
| 6 | -2.11024 | 0.627 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.63868 | 0.125 | air | asphere |
| 8 | -95.0566 | 0.378 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.71828 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.104164 | 1.03129E-03 | -2.7803E-01 | 7.26885E-01 | -7.32175E-01 | -2.42033E+00 | -2.07534E-01 | 0 |
| 3 | -3.40924 | -2.37617E-01 | -1.68202E-01 | -2.2975E+00 | 5.19435E+00 | -7.67649E-01 | -8.55957E+00 | 0 |
| 4 | -9.04052 | -1.83454E-01 | -4.07206E-01 | -1.60271E+00 | 7.08181E+00 | -7.7018E+00 | 0 | 0 |
| 5 | -1 | 1.96165E-01 | -4.11771E-01 | 8.90982E-01 | 9.67101E-02 | -3.43454E-01 | 0 | 0 |
| 6 | -1.36384 | 1.97473E-01 | -1.82217E+00 | 6.68363E+00 | -1.58037E+01 | 2.06755E+01 | -1.24862E+01 | 2.46138E+00 |
| 7 | -4.01256 | -4.23173E-01 | 4.44888E-01 | -5.38065E-01 | 7.49149E-02 | 7.20128E-01 | -6.48031E-01 | 1.77124E-01 |
| 8 | -1 | -3.20864E-01 | 3.4598E-02 | 1.86685E-01 | -9.17993E-02 | -1.64712E-02 | 1.43374E-02 | -1.75189E-03 |
| 9 | -6.74569 | -2.48962E-01 | 2.07473E-01 | -1.59797E-01 | 8.8647E-02 | -3.27987E-02 | 6.98729E-03 | -6.64749E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.16 | mm | 0.0333 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
