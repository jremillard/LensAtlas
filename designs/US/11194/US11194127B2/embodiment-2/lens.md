# Wide-angle lens, 6 elements, 1.82 mm, f/2.32

- lens: US11194127B2/embodiment-2
- source: US11194127B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.32
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 1.82 mm at f/2.32, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.56 | 0.877 | 1.544 / 56 | element 1, asphere |
| 2 | -88.329 | 0.307 | air | asphere |
| 3 | 2.535 | 0.301 | 1.68 / 18.4 | element 2, asphere |
| 4 | 2.883 | 0.367 | air | asphere |
| 5 | infinity | -0.023 | air | stop |
| 6 | 3.276 | 0.717 | 1.544 / 56 | element 3, asphere |
| 7 | -1.124 | 0.049 | air | asphere |
| 8 | 3.966 | 0.25 | 1.68 / 18.4 | element 4, asphere |
| 9 | 1.681 | 0.616 | air | asphere |
| 10 | -2.369 | 0.815 | 1.544 / 56 | element 5, asphere |
| 11 | -0.676 | 0.03 | air | asphere |
| 12 | 1.361 | 0.34 | 1.582 / 30.2 | element 6, asphere |
| 13 | 0.508 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.07975 | 1.3703E-01 | -5.6278E-02 | 2.126E-02 | -5.6311E-03 | 9.6405E-04 | -9.3491E-05 | 3.8879E-06 |
| 2 | -90 | 1.4488E-01 | 2.6053E-01 | -7.3392E-01 | 1.1878E+00 | -9.5772E-01 | 3.3149E-01 | 0 |
| 3 | -0.54669 | -3.0275E-02 | 2.8305E-01 | -4.3159E-01 | 1.762E-01 | 0 | 0 | 0 |
| 4 | -44.843 | 1.9148E-01 | 1.136E-01 | -7.31E-01 | 7.1989E-01 | 0 | 0 | 0 |
| 6 | 23.575 | -9.3754E-02 | -3.1824E-01 | 2.1695E-01 | -2.4833E+00 | 0 | 0 | 0 |
| 7 | 0.11082 | -2.0388E-01 | 2.0903E+00 | -1.0596E+01 | 3.3593E+01 | -6.9516E+01 | 7.9045E+01 | -3.8315E+01 |
| 8 | -0.58085 | -6.0924E-01 | 2.0708E+00 | -7.0148E+00 | 1.5789E+01 | -2.223E+01 | 1.6081E+01 | -4.4115E+00 |
| 9 | -1.4865 | -4.2104E-01 | 8.7347E-01 | -1.6685E+00 | 2.4759E+00 | -2.5056E+00 | 1.4525E+00 | -3.5358E-01 |
| 10 | 1.5222 | 1.4602E-01 | -2.004E-01 | 3.5395E-01 | -3.8121E-01 | 2.4531E-01 | -8.4315E-02 | 1.2002E-02 |
| 11 | -1.6321 | 3.6808E-01 | -7.0827E-01 | 7.0108E-01 | -3.6792E-01 | 1.1022E-01 | -1.8301E-02 | 1.3282E-03 |
| 12 | -45.93 | -1.1214E-01 | -1.0364E-01 | 9.7793E-02 | -3.0794E-02 | 4.6628E-03 | -3.2976E-04 | 7.719E-06 |
| 13 | -5.0384 | -1.5285E-01 | 8.7878E-02 | -3.9413E-02 | 1.1568E-02 | -2.103E-03 | 2.1266E-04 | -8.9904E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.87 | mm | 0.183 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 1, 2 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
