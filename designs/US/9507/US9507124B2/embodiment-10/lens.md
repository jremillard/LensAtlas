# Wide-angle lens, 4 elements, 0.96 mm, f/2

- lens: US9507124B2/embodiment-10
- source: US9507124B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 0.96 mm at f/2, with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.229 | 0.36 | 1.535 / 55.7 | element 1, asphere |
| 2 | 0.864 | 0.658 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 128.501 | 0.555 | 1.535 / 55.7 | element 2, asphere |
| 5 | -2.35 | 0.166 | air | asphere |
| 6 | 0.945 | 0.968 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.53 | 0.03 | air | asphere |
| 8 | -1.339 | 0.23 | 1.65 / 21.4 | element 4, asphere |
| 9 | 1.815 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.5404 | 1.4191E+00 | -2.9536E+00 | 4.8713E+00 | -4.305E+00 | 1.488E+00 | 0 | 0 |
| 2 | -0.45008 | 3.0543E+00 | -4.4701E+00 | 2.7637E-01 | 6.5816E+01 | -1.3649E+02 | 0 | 0 |
| 4 | 90 | -1.0233E+00 | 7.5416E+00 | -7.3017E+01 | 1.0312E+02 | 6.2334E+02 | -7.0874E+02 | 0 |
| 5 | 5.9716 | -1.2944E+00 | 2.9471E-01 | 3.4244E+00 | -1.2323E+01 | 3.9044E+00 | -1.7012E+00 | 0 |
| 6 | -7.9977 | 4.327E-02 | -1.2906E-01 | -4.8833E-01 | 1.2577E+00 | -9.1187E-01 | 2.5721E-01 | 0 |
| 7 | -4.0118 | 4.3414E-01 | -2.4343E+00 | 5.2589E+00 | -6.0785E+00 | 2.9616E+00 | -1.1138E-01 | 0 |
| 8 | -0.50552 | 1.5736E+00 | -9.6931E+00 | 2.359E+01 | -2.7814E+01 | 1.1409E+01 | 4.9209E+00 | -4.0189E+00 |
| 9 | -48.328 | 7.6222E-01 | -4.182E+00 | 1.0058E+01 | -1.3757E+01 | 1.1016E+01 | -4.8401E+00 | 9.1212E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.81 | mm | 0.00648 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.15 | mm | 0.0092 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
