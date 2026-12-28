# Infrared lens, 4 elements, 1.5 mm, f/1.65

- lens: US8730590B1/embodiment-1
- source: US8730590B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 1.65
- half_field_deg: 42.5
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 1.5 mm at f/1.65, with a half field of 42.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53 | 0.504 | 1.537 | element 1, asphere |
| 2 | 2.048 | 0.161 | air | asphere |
| 3 | infinity | 0.051 | air | stop |
| 4 | -17.732 | 0.512 | 1.537 | element 2, asphere |
| 5 | -1.435 | 0.179 | air | asphere |
| 6 | -0.591 | 0.411 | 1.537 | element 3, asphere |
| 7 | -0.628 | 0.03 | air | asphere |
| 8 | 0.636 | 0.384 | 1.527 | element 4, asphere |
| 9 | 0.651 | 0.45 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.184 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6674 | 2.3974E-01 | -5.3629E-02 | 3.7702E-01 | 2.1555E-02 | 0 | 0 | 0 |
| 2 | -39.48 | 9.3996E-01 | -9.9996E-01 | 5.6491E-01 | -3.2878E+00 | -5.6546E-01 | -2.7286E-08 | 0 |
| 4 | 10 | -1.8239E-01 | -3.2549E+00 | 3.4439E+01 | -1.7347E+02 | 9.1096E-09 | 0 | 0 |
| 5 | 2.1667 | -1.1276E-01 | -7.2176E-01 | 2.2253E+00 | -5.445E+00 | -9.8838E+00 | 7.1686E-09 | 0 |
| 6 | -8.746 | -2.7784E+00 | 1.1358E+01 | -4.6915E+01 | 1.0615E+02 | -8.217E+01 | 1.7194E+00 | 0 |
| 7 | -0.47129 | -1.6105E-01 | -2.9268E+00 | 2.7038E+01 | -9.7634E+01 | 1.5974E+02 | -9.0349E+01 | 0 |
| 8 | -7.1013 | 6.4124E-01 | -3.3477E+00 | 8.1006E+00 | -1.1641E+01 | 9.7582E+00 | -4.3966E+00 | 8.1711E-01 |
| 9 | -3.483 | -3.3218E-02 | -7.8089E-01 | 1.9548E+00 | -2.5335E+00 | 1.8055E+00 | -6.6973E-01 | 1.0018E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.41 | mm | 0.0673 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers.
- The table prints no Abbe numbers; its last column is the focal length of each lens element.
