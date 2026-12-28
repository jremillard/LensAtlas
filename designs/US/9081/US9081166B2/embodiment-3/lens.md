# Camera lens, 11 elements, 1 mm, f/1.25

- lens: US9081166B2/embodiment-3
- source: US9081166B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: 14.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 11 elements and 4 aspheric
surfaces. The focal length is 1 mm at f/1.25, with a half field of 14.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1813 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6437 | 0.1991 | 1.713 / 53.9 | element 1 |
| 2 | 4.8713 | 0.1107 | air |  |
| 3 | 1.1959 | 0.0303 | 1.757 / 47.7 | element 2 |
| 4 | 2.2031 | 0.0012 | 1.52184 / 52.1 | element 3 |
| 5 | 2.7374 | 0.0652 | air | asphere |
| 6 | -3.192 | 0.0182 | 1.90366 / 31.3 | element 4 |
| 7 | 0.4635 | 0.1269 | 1.62041 / 60.3 | element 5 |
| 8 | -1.4086 | -0.0063 | air |  |
| 9 | infinity | 0.0242 | air | stop |
| 10 | 6.6732 | 0.0194 | 1.713 / 53.9 | element 6 |
| 11 | 0.4848 | 0.1725 | air |  |
| 12 | 0.5697 | 0.0592 | 1.80139 / 45.4 | element 7, asphere |
| 13 | 10.2487 | 0.0246 | air | asphere |
| 14 | -3.9939 | 0.0145 | 1.69895 / 30 | element 8 |
| 15 | 0.7777 | 0.0638 | air |  |
| 16 | 0.7264 | 0.0758 | 1.62262 / 58.2 | element 9, asphere |
| 17 | -0.9939 | 0.1114 | air |  |
| 18 | 0.9111 | 0.031 | 2.001 / 29.1 | element 10 |
| 19 | 4.5047 | 0.1006 | air |  |
| 20 | -0.3324 | 0.0145 | 1.53172 / 48.8 | element 11 |
| 21 | 2.2687 | 0.149393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.29038E+00 | -1.61668E+00 | 1.54259E+01 | 8.31017E+00 |
| 12 | 0 | 1.81413E+00 | 6.17009E+00 | -1.06518E+01 | -3.34452E+02 |
| 13 | 0 | 3.16602E+00 | 0 | 0 | 0 |
| 16 | 0 | 2.99114E+00 | -1.05307E+01 | 1.38336E+02 | -1.03341E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.14939 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
