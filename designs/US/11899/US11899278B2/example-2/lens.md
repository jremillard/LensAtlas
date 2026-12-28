# Telephoto lens, 13 elements, 130.967 mm, f/1.85

- lens: US11899278B2/example-2
- source: US11899278B2
- example: Numerical Example 2, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.967
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sony Group Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and one aspheric surface. The focal length is 130.967 mm at f/1.85, with a half
field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.892 | 7.9909 | 1.61997 / 63.88 | element 1 |
| 2 | 107.622 | 0.4 | air |  |
| 3 | 47.657 | 13.5 | 1.437 / 95.1 | element 2 |
| 4 | 211.563 | 1 | air |  |
| 5 | 156.897 | 2.5 | 1.673 / 38.26 | element 3 |
| 6 | 35.791 | 2.075729657 | air |  |
| 7 | 39.725 | 10.29014461 | 1.61997 / 63.88 | element 4 |
| 8 | 127.161 | 0.5 | air |  |
| 9 | 77.395 | 5.7859 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 394.59 | 2 | air |  |
| 11 | 137.766 | 3.423 | 1.94595 / 17.98 | element 6 |
| 12 | infinity | 1.9 | 1.673 / 38.26 | element 7 |
| 13 | 35.702 | 4.1817 | air |  |
| 14 | 92.537 | 1.6 | 1.64769 / 33.84 | element 8 |
| 15 | 57.085 | 17.994 | air |  |
| 16 | infinity | 16.3845 | air | stop |
| 17 | 115.346 | 1.25 | 1.8 / 29.84 | element 9 |
| 18 | 46.222 | 5.5 | 1.72916 / 54.67 | element 10 |
| 19 | -143.73 | 5.0873 | air |  |
| 20 | -176.222 | 10 | 1.7495 / 35.33 | element 11 |
| 21 | -35.941 | 1.29 | 1.51742 / 52.15 | element 12 |
| 22 | -899.444 | 5 | air |  |
| 23 | -66.014 | 1.28 | 1.6968 / 55.46 | element 13 |
| 24 | -439.292 | 18.05 | air |  |
| 25 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.762104E-06 | -3.056544E-10 | 1.29602E-13 | 6.42518E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.967 | mm | 0.524 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
