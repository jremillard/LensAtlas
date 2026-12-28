# Wide-angle lens, 5 elements, 1.31 mm, f/2.05

- lens: US8743480B2/embodiment-6
- source: US8743480B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 2.05
- half_field_deg: 49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.31 mm at f/2.05, with a
half field of 49 degrees.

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
- Half field: 49.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.568 | 0.395 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.392 | 0.213 | air | asphere |
| 3 | -5.47 | 0.25 | 1.544 / 55.9 | element 2, asphere |
| 4 | -5.476 | 0.03 | air | asphere |
| 5 | infinity | 0.113 | air | stop |
| 6 | 2.526 | 0.521 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.605 | 0.163 | air | asphere |
| 8 | -0.286 | 0.25 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.844 | 0.078 | air | asphere |
| 10 | 0.553 | 0.478 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.75 | 0.25 | air | asphere |
| 12 | infinity | 0.6 | 1.517 / 64.2 |  |
| 13 | infinity | 0.106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.489 | 1.6382E-01 | -8.0097E-02 | 8.7017E-03 | 5.2961E-02 | -3.9369E-02 | 9.5864E-03 | 0 |
| 2 | -17.886 | 2.6955E-01 | -2.6186E-01 | 6.1572E-01 | -1.1355E+00 | 1.4759E+00 | -7.5372E-01 | 0 |
| 3 | 76.996 | 2.8909E-01 | -8.0713E+00 | 4.7701E+01 | -1.5193E+02 | 1.8703E+02 | 0 | 0 |
| 4 | 31.624 | -1.2832E+00 | -1.7303E+00 | 2.9696E+01 | -1.2482E+02 | 1.9727E+02 | 0 | 0 |
| 6 | -5.9203 | -1.6106E+00 | 4.4506E+00 | -1.118E+02 | 8.5636E+02 | -3.3211E+03 | 5.7411E+03 | 0 |
| 7 | -9.9119 | -4.6857E+00 | 2.1824E+01 | -6.9736E+01 | 1.2166E+02 | -1.1061E+02 | 0 | 0 |
| 8 | -2.7441 | -3.8584E+00 | 3.9942E+01 | -1.6353E+02 | 3.6551E+02 | -4.2451E+02 | 1.7235E+02 | 0 |
| 9 | -0.6256 | -1.0027E+00 | 1.438E+01 | -4.5886E+01 | 8.0064E+01 | -7.73E+01 | 3.1662E+01 | 0 |
| 10 | -7.5832 | 1.8899E-01 | -9.89E-01 | 2.1991E+00 | -3.1333E+00 | 2.4817E+00 | -9.7947E-01 | 1.5142E-01 |
| 11 | 0.13795 | 7.274E-03 | -8.0898E-01 | 1.8082E+00 | -2.3341E+00 | 1.6927E+00 | -6.4926E-01 | 1.0288E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.75 | mm | 0.102 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 670.29 | mm | 5.36 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.95 | mm | 0.0076 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.83 | mm | 0.00664 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
