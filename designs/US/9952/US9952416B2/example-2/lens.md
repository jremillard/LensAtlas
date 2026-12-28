# Camera lens, 14 elements, 49 mm, f/1.41

- lens: US9952416B2/example-2
- source: US9952416B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49
- f_number: 1.41
- half_field_deg: 24.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 49 mm at
f/1.41, with a half field of 24.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.832 | 2.06 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 33.439 | 16.38 | air | asphere |
| 3 | -53.919 | 2 | 1.64769 / 33.79 | element 2 |
| 4 | 83.979 | 8.11 | 2.00069 / 25.46 | element 3 |
| 5 | -107.153 | 1.97 | air |  |
| 6 | 58.391 | 11.82 | 1.6968 / 55.53 | element 4 |
| 7 | -43.427 | 1.5 | 1.74077 / 27.79 | element 5 |
| 8 | 97.492 | 10.12 | air |  |
| 9 | -40.473 | 1.5 | 1.69895 / 30.13 | element 6 |
| 10 | 82.697 | 8.74 | 1.43875 / 94.93 | element 7 |
| 11 | -70.821 | 0.76 | air |  |
| 12 | 221.816 | 8.63 | 1.84666 / 23.78 | element 8 |
| 13 | -65.844 | 1.2 | air |  |
| 14 | infinity | 12.67 | air | stop |
| 15 | 35.187 | 12 | 1.497 / 81.61 | element 9, asphere |
| 16 | 157.338 | 0.44 | air | asphere |
| 17 | 32.095 | 12 | 1.43875 / 94.93 | element 10 |
| 18 | -270.555 | 2.59 | 1.64769 / 33.79 | element 11 |
| 19 | 37.108 | 4.29 | air |  |
| 20 | -140.818 | 2 | 1.88202 / 37.22 | element 12 |
| 21 | 282.542 | 4.5 | air | asphere |
| 22 | 178.092 | 5.96 | 1.6516 / 58.55 | element 13 |
| 23 | -63.32 | 4.43 | air |  |
| 24 | -50.42 | 2 | 1.84666 / 23.78 | element 14 |
| 25 | -126.917 | 13.95 | air |  |
| 26 | infinity | 2.4 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.16574E-06 | -1.51769E-09 | 1.19325E-12 | 0 |
| 2 | 0 | 7.45073E-07 | -1.98214E-09 | 5.16275E-13 | 0 |
| 15 | 0 | 1.21497E-06 | 3.62905E-10 | 1.07171E-12 | 0 |
| 16 | 0 | 1.75742E-07 | -1.99527E-09 | 5.36732E-13 | 0 |
| 21 | 0 | 1.26443E-05 | 1.21726E-08 | 1.20869E-11 | 2.14183E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.39 deg | 22.5 | mm | 0.45 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
