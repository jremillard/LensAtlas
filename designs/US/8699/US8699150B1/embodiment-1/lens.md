# Wide-angle lens, 5 elements, 0.91 mm, f/2.45

- lens: US8699150B1/embodiment-1
- source: US8699150B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.91
- f_number: 2.45
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 0.91 mm at f/2.45, with a
half field of 85 degrees.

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
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.403 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.9 | 0.5 | air | asphere |
| 3 | -2.751 | 0.618 | 1.64 / 23.3 | element 2, asphere |
| 4 | -2.29 | 0.07 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 6.211 | 0.656 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.465 | 0.07 | air | asphere |
| 8 | -1.375 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | 0.972 | 0.129 | air | asphere |
| 10 | -8.178 | 0.687 | 1.535 / 55.7 | element 5, asphere |
| 11 | -0.708 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 16.652 | 2.4918E-02 | 5.7328E-04 | -5.9446E-06 | 0 | 0 |
| 2 | 0.24499 | -3.7055E-01 | 1.069E-01 | -3.139E-01 | 0 | 0 |
| 3 | 10.597 | -3.5148E-01 | 4.1663E-01 | 7.4288E-01 | -1.6657E+00 | 0 |
| 4 | 11.141 | -5.9368E-01 | 2.0302E+00 | -2.8929E+00 | 1.427E-01 | 6.14E-32 |
| 6 | -50 | -1.5832E+00 | 7.1682E+00 | -9.3423E+01 | 3.2903E+02 | -2.1107E-04 |
| 7 | -0.67771 | 8.098E-01 | -2.1104E-01 | -3.6347E+00 | 4.3906E-01 | 0 |
| 8 | -34.737 | -2.9704E+00 | 1.6208E+01 | -5.1769E+01 | 9.2727E+01 | -7.0292E+01 |
| 9 | -12.057 | -5.4731E-01 | 1.9178E+00 | -4.6215E+00 | 5.4493E+00 | -2.6513E+00 |
| 10 | -15.904 | 7.7425E-01 | -1.1389E+00 | 6.7579E-01 | 2.3617E-01 | -4.7929E-01 |
| 11 | -1.5687 | 9.1424E-02 | -6.7397E-02 | 1.7632E+00 | -2.4032E+00 | 8.9055E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.91 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.02 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.82 | mm | 0.00656 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.85 | mm | 0.0068 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
