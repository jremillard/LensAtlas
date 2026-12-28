# Camera lens, 19 elements, 34 mm, f/1.23

- lens: US11835790B2/example-3
- source: US11835790B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.23
- half_field_deg: 32.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 19 elements and 4 aspheric surfaces. The focal length is 34 mm at f/1.23,
with a half field of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.6278 | 2.5 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 32.302 | 7.87 | air | asphere |
| 3 | 407.22 | 3.09 | 1.883 / 40.8 | element 2 |
| 4 | -283.116 | 9.23 | air |  |
| 5 | -36.919 | 3.52 | 1.54814 / 45.8 | element 3 |
| 6 | 193.736 | 13.39 | 1.883 / 40.8 | element 4 |
| 7 | -48.721 | 1.41 | air |  |
| 8 | -39.862 | 3.58 | 1.78472 / 25.7 | element 5 |
| 9 | -90.63 | 0.2 | air |  |
| 10 | 88.84 | 7.2 | 1.83481 / 42.7 | element 6 |
| 11 | -136.601 | 10.9 | air |  |
| 12 | 72.719 | 6.82 | 1.883 / 40.8 | element 7 |
| 13 | -134.794 | 0.2 | air |  |
| 14 | -230.141 | 6.94 | 1.53775 / 74.7 | element 8 |
| 15 | -38.462 | 2.62 | 1.66565 / 35.6 | element 9 |
| 16 | 163.474 | 2.13 | air |  |
| 17 | infinity | 3.84 | air | stop |
| 18 | -68.31 | 1.2 | 1.66565 / 35.6 | element 10 |
| 19 | 19.157 | 1 | 1.60401 / 20.8 | element 11 |
| 20 | 19.879 | 11.99 | 1.59522 / 67.7 | element 12 |
| 21 | -99.232 | 2.01 | air |  |
| 22 | -41.91 | 1.5 | 1.66565 / 35.6 | element 13 |
| 23 | -669.65 | 0.2 | air |  |
| 24 | 62.047 | 7.24 | 1.95375 / 32.3 | element 14 |
| 25 | -51.659 | 0.2 | air |  |
| 26 | -1006.555 | 5.05 | 1.497 / 81.5 | element 15 |
| 27 | -41.718 | 1.5 | 1.69895 / 30.1 | element 16 |
| 28 | 182.894 | 1.56 | air |  |
| 29 | -242.87 | 1.5 | 1.60342 / 38 | element 17 |
| 30 | 111.244 | 1.51 | 1.85896 / 22.7 | element 18 |
| 31 | 111.695 | 0.81 | air |  |
| 32 | 74.477 | 3.81 | 1.854 / 40.4 | element 19, asphere |
| 33 | -262.535 | 19.46 | air | asphere |
| 34 | infinity | 1.3 | 1.559 / 60 |  |
| 35 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.40003E-06 | 1.43452E-10 | 7.93768E-13 | 0 |
| 2 | 0 | -1.79587E-06 | -2.98375E-09 | 2.99392E-12 | 0 |
| 32 | 0 | -7.48301E-06 | -2.39211E-10 | -1.60827E-10 | 3.8748E-13 |
| 33 | 0 | 1.2508E-06 | 5.00161E-09 | -1.60849E-10 | 3.94729E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.95 | mm | 0.0838 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
