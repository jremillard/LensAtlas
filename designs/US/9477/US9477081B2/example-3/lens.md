# Wide-angle lens, 13 elements, 2.4 mm, f/1.84

- lens: US9477081B2/example-3
- source: US9477081B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 1.84
- half_field_deg: 58.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 2.4 mm at f/1.84, with a half field of
58.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21474.83648 | 1.686 | 1.58913 / 61.25 | element 1, asphere |
| 2 | 15.06697 | 2.486 | air | asphere |
| 3 | 16.86958 | 0.802 | 1.497 / 81.54 | element 2 |
| 4 | 6.1316 | 3.269 | air |  |
| 5 | -31.54843 | 0.802 | 1.497 / 81.54 | element 3 |
| 6 | 5.20574 | 1.66 | air |  |
| 7 | -52.64058 | 1.751 | 1.92286 / 18.9 | element 4 |
| 8 | 214.02928 | 3.005 | 1.738 / 32.26 | element 5 |
| 9 | -9.47401 | 0.307 | air |  |
| 10 | -6.2295 | 2.65 | 1.7725 / 49.6 | element 6 |
| 11 | -10.60708 | 0.916 | air |  |
| 12 | 19.02998 | 3.416 | 1.804 / 46.58 | element 7 |
| 13 | 4.52918 | 3.374 | 1.60562 / 43.7 | element 8 |
| 14 | -26.55282 | 1.002 | air |  |
| 15 | infinity | 1.001 | air | stop |
| 16 | 9.16758 | 2.7 | 1.497 / 81.54 | element 9 |
| 17 | -11.22203 | 0.171 | air |  |
| 18 | 31.63062 | 0.802 | 1.883 / 40.76 | element 10 |
| 19 | 5.45241 | 3.023 | 1.43875 / 94.93 | element 11 |
| 20 | -13.3998 | 0.171 | air |  |
| 21 | 8.20567 | 3.625 | 1.43875 / 94.93 | element 12 |
| 22 | -6.57412 | 0.805 | 1.883 / 40.76 | element 13 |
| 23 | -11.73505 | 1 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45.18842 | 2.2215434E-03 | -4.6111256E-04 | 4.3292428E-05 | -1.8490079E-06 | -2.7486071E-08 | 3.4638401E-09 | 3.1042712E-10 |
| 2 | -0.39049273 | 2.4170077E-03 | -3.6420709E-04 | 5.4029768E-06 | 5.460444E-07 | 4.4332667E-08 | -5.373424E-10 | 5.1415518E-10 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 1 | 5.4178934E-11 | -1.129121E-11 | 3.4480997E-13 | 8.3000478E-15 |
| 2 | 1.935728E-11 | -1.3459792E-11 | 4.6917769E-13 | 2.6923755E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
