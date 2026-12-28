# Miniature camera lens, 5 elements, 2.89 mm, f/1.85

- lens: US9250420B2/embodiment-1
- source: US9250420B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 1.85
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.89 mm at f/1.85, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.103 | air | stop |
| 2 | 1.428 | 0.241 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.38 | 0.195 | air | asphere |
| 4 | infinity | -0.064 | air |  |
| 5 | 4.474 | 0.569 | 1.544 / 55.9 | element 2, asphere |
| 6 | -1.522 | 0.03 | air | asphere |
| 7 | 3.032 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 8 | 1.427 | 0.665 | air | asphere |
| 9 | -1.136 | 0.527 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.773 | 0.03 | air | asphere |
| 11 | 1.887 | 0.544 | 1.64 / 23.3 | element 5, asphere |
| 12 | 0.925 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2674 | -3.3778E-02 | 2.9566E-02 | -8.3571E-01 | 1.0942E+00 | -6.789E-01 | 0 | 0 |
| 3 | -0.71903 | -9.5008E-04 | -9.1849E-02 | -4.7355E-01 | 8.7037E-01 | -6.6564E-01 | 0 | 0 |
| 5 | -99 | 1.727E-01 | -1.3872E-01 | -2.5014E-01 | 1.6099E+00 | -2.1622E+00 | 9.3497E-01 | 0 |
| 6 | -8.2943 | -1.7255E-01 | -1.4313E-01 | 1.0022E+00 | -2.5049E+00 | 3.1061E+00 | -1.2953E+00 | 0 |
| 7 | -7.1335 | -1.909E-01 | 7.1017E-02 | -6.3821E-02 | -1.5437E-01 | 5.0524E-01 | -3.785E-01 | 0 |
| 8 | -1.6495 | -2.9438E-01 | 4.4999E-01 | -7.3205E-01 | 7.8588E-01 | -4.4146E-01 | 8.9052E-02 | 0 |
| 9 | -2.4482 | 1.5649E-02 | -4.2104E-01 | 1.0388E+00 | -1.2602E+00 | 1.0086E+00 | -4.4227E-01 | 7.1003E-02 |
| 10 | -1.4372 | 1.7451E-01 | -6.8025E-01 | 1.302E+00 | -1.5723E+00 | 1.1906E+00 | -4.673E-01 | 7.121E-02 |
| 11 | -1.2409 | -2.0774E-01 | 1.3401E-01 | -6.3093E-02 | 1.9169E-02 | -3.4638E-03 | 3.3763E-04 | -1.3848E-05 |
| 12 | -5.7696 | -7.1913E-02 | 3.5796E-02 | -1.3126E-02 | 2.9407E-03 | -3.9837E-04 | 3.1869E-05 | -1.2626E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 96.64 | mm | 0.773 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 98.139): weak meniscus (R 1.428/1.380); the rounded
  table values give 98.14 against 96.64, too sensitive to compare.
