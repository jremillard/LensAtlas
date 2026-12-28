# Miniature camera lens, 5 elements, 4.94 mm, f/2.66

- lens: US10437017B2/embodiment-5
- source: US10437017B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.94
- f_number: 2.66
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.94 mm at f/2.66, with a half field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.364 | air | stop |
| 2 | 1.385 | 0.7 | 1.544 / 56 | element 1, asphere |
| 3 | 12.839 | 0.138 | air | asphere |
| 4 | 17.448 | 0.23 | 1.642 / 22.5 | element 2, asphere |
| 5 | 2.833 | 0.367 | air | asphere |
| 6 | -5.653 | 0.478 | 1.66 / 20.4 | element 3, asphere |
| 7 | -6.027 | 0.735 | air | asphere |
| 8 | 2.552 | 0.454 | 1.511 / 56.8 | element 4, asphere |
| 9 | 1.773 | 0.392 | air | asphere |
| 10 | 8.391 | 0.712 | 1.639 / 23.3 | element 5, asphere |
| 11 | 5.376 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.48992 | 2.4596E-02 | 2.0123E-02 | -4.5871E-03 | 1.4505E-02 | -1.9147E-03 | 0 | 0 |
| 3 | -34.402 | -1.7225E-03 | 1.077E-01 | -1.5384E-01 | 1.5279E-01 | -9.6891E-02 | 0 | 0 |
| 4 | -76.086 | -4.1293E-02 | 3.0658E-01 | -4.6499E-01 | 4.1803E-01 | -2.3246E-01 | 0 | 0 |
| 5 | -11.262 | 6.6713E-03 | 4.1832E-01 | -1.0017E+00 | 2.03E+00 | -2.1965E+00 | 1.006E+00 | 0 |
| 6 | -51.435 | -2.0423E-01 | 1.7849E-01 | -2.1913E-01 | 5.1377E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 7 | 10.899 | -1.4029E-01 | 2.2038E-01 | -3.06E-01 | 4.1052E-01 | -2.4813E-01 | 5.3857E-02 | 0 |
| 8 | 0.12481 | -2.6037E-01 | 1.101E-01 | -9.0493E-02 | 6.7109E-02 | -2.5802E-02 | 4.89E-03 | -3.6962E-04 |
| 9 | -7.8553 | -1.0742E-01 | 9.7588E-03 | 6.0292E-03 | -4.7586E-03 | 2.229E-03 | -5.5885E-04 | 5.2124E-05 |
| 10 | -99.871 | -9.9579E-02 | 4.6666E-02 | -1.353E-02 | 2.4387E-03 | -2.0141E-04 | -9.755E-06 | 2.0648E-06 |
| 11 | -54.624 | -6.7912E-02 | 1.5948E-02 | 3.0632E-03 | -2.8415E-03 | 7.0872E-04 | -8.0809E-05 | 3.5994E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -280.78 | mm | 2.25 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.16 | mm | 0.113 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -25.8 | mm | 0.206 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
