# Telephoto lens, 17 elements, 179.74 mm, f/3.61

- lens: US12554178B2/example-6
- source: US12554178B2
- example: Numerical Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.74
- f_number: 3.61
- half_field_deg: 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 179.74 mm at f/3.61, with a
half field of 6.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.765 | 5.14 | 1.48749 / 70.2 | element 1 |
| 2 | -281.582 | 0.13 | air |  |
| 3 | 91.383 | 4.03 | 1.85045 / 24.1 | element 2 |
| 4 | 265.043 | 0.13 | air |  |
| 5 | 55.834 | 6.98 | 1.4959 / 82.3 | element 3 |
| 6 | -803.214 | 1.87 | 1.90057 / 37.4 | element 4 |
| 7 | 45.295 | 60.69 | air |  |
| 8 | 61.343 | 5.09 | 1.49626 / 81.9 | element 5 |
| 9 | -191.306 | 0.2 | air |  |
| 10 | 63.177 | 1.38 | 1.65679 / 33.4 | element 6 |
| 11 | 35.567 | 4.89 | 1.49594 / 82.2 | element 7 |
| 12 | 1015.441 | 2.91 | air |  |
| 13 | infinity | 2.97 | air | stop |
| 14 | -441.273 | 1.82 | 1.8727 / 40 | element 8 |
| 15 | 45.301 | 2.93 | air |  |
| 16 | -86.856 | 1.92 | 1.5506 / 73.5 | element 9 |
| 17 | 59.078 | 2.34 | 1.92307 / 18.9 | element 10 |
| 18 | 91.53 | 2.76 | air |  |
| 19 | 132.865 | 5.52 | 1.58313 / 59.4 | element 11, asphere |
| 20 | -45.861 | 5.21 | air | asphere |
| 21 | 41.795 | 5.23 | 1.497 / 81.5 | element 12, asphere |
| 22 | -49.974 | 1.73 | air | asphere |
| 23 | -53.451 | 1.68 | 1.58313 / 59.4 | element 13, asphere |
| 24 | 171.716 | 2.08 | air | asphere |
| 25 | -715.192 | 3.55 | 1.72815 / 54.8 | element 14 |
| 26 | -37.815 | 1.69 | 1.49686 / 81.8 | element 15 |
| 27 | 29.514 | 3.67 | air |  |
| 28 | -74.124 | 1.95 | 1.49677 / 81.8 | element 16 |
| 29 | 96.84 | 18.07 | air |  |
| 30 | 47.841 | 5.82 | 1.50014 / 75 | element 17 |
| 31 | 2136.195 | 39.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 1.66443E-06 | -1.27178E-08 | 8.42385E-11 | -3.46335E-13 |
| 20 | 0 | -5.27117E-08 | -6.27583E-09 | 5.90998E-11 | -2.85565E-13 |
| 21 | 0 | -1.0021E-06 | 5.17853E-09 | -2.89728E-11 | 6.91598E-14 |
| 22 | 0 | 4.38864E-06 | 3.76368E-09 | -2.97459E-11 | 7.92153E-14 |
| 23 | 0 | -4.34639E-06 | 6.23992E-08 | -2.59621E-10 | 4.42919E-13 |
| 24 | 0 | -4.37763E-06 | 6.2806E-08 | -2.73663E-10 | 5.0578E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.74 | mm | 0.719 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.06 | mm | 0.156 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.86 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
