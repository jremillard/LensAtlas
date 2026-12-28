# Camera lens, 11 elements, 1 mm, f/1.25

- lens: US9081166B2/embodiment-2
- source: US9081166B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: 14.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 11 elements and 4 aspheric
surfaces. The focal length is 1 mm at f/1.25, with a half field of 14.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3773 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.796 | 0.0842 | 1.84666 / 23.8 | element 1 |
| 2 | 2.2281 | 0.0366 | air |  |
| 3 | 0.7918 | 0.1005 | 1.48749 / 70.4 | element 2 |
| 4 | 13.996 | 0.0371 | air |  |
| 5 | -38.111 | 0.0303 | 1.84666 / 23.8 | element 3 |
| 6 | 0.6371 | 0.0811 | air |  |
| 7 | 0.5609 | 0.0182 | 1.84666 / 23.8 | element 4 |
| 8 | 0.3251 | 0.1572 | 1.80139 / 45.4 | element 5 |
| 9 | 2.0773 | 0.0455 | air | asphere |
| 10 | infinity | 0.0242 | air | stop |
| 11 | 3.8409 | 0.0194 | 1.7433 / 49.2 | element 6 |
| 12 | 0.4289 | 0.1556 | air |  |
| 13 | 0.6883 | 0.0485 | 1.80139 / 45.4 | element 7, asphere |
| 14 | 6.9878 | 0.0242 | air |  |
| 15 | 2.8852 | 0.0145 | 1.69895 / 30 | element 8 |
| 16 | 0.544 | 0.0063 | air |  |
| 17 | 0.5457 | 0.1803 | 1.80139 / 45.4 | element 9, asphere |
| 18 | 3.8031 | 0.0468 | air | asphere |
| 19 | 0.7485 | 0.0461 | 1.92286 / 20.9 | element 10 |
| 20 | -10.2328 | 0.1262 | air |  |
| 21 | -0.3464 | 0.0145 | 1.92286 / 20.9 | element 11 |
| 22 | -1.0401 | 0.157471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 6.95589E-01 | 3.6728E-01 | -2.13614E+00 | 0 |
| 13 | 0 | -1.21486E+00 | 1.97963E+01 | -2.56762E+02 | 9.39802E+02 |
| 17 | 0 | 2.83045E+00 | -1.90029E+01 | 2.08845E+02 | -6.69473E+02 |
| 18 | 0 | -3.17054E-01 | -1.971E+01 | 1.07629E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9999 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.15748 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
