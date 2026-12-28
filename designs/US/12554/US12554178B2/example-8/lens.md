# Telephoto lens, 22 elements, 179.93 mm, f/3.6

- lens: US12554178B2/example-8
- source: US12554178B2
- example: Numerical Example 8, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.93
- f_number: 3.6
- half_field_deg: 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 22 elements and 2 aspheric surfaces. The focal length is 179.93 mm at f/3.6, with a
half field of 6.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 390.101 | 7.01 | 1.48749 / 70.2 | element 1 |
| 2 | -109.067 | 0.18 | air |  |
| 3 | 116.523 | 7.52 | 1.49652 / 81.8 | element 2 |
| 4 | -96.991 | 1.97 | 1.90063 / 37.4 | element 3 |
| 5 | 831.126 | 0.19 | air |  |
| 6 | 106.176 | 6.64 | 1.74772 / 27.7 | element 4 |
| 7 | -124.914 | 1.97 | 1.90065 / 37.3 | element 5 |
| 8 | 284.827 | 6.57 | air |  |
| 9 | 56.798 | 1.94 | 1.82269 / 41.3 | element 6 |
| 10 | 43.696 | 8.12 | air |  |
| 11 | infinity | 29.94 | air | stop |
| 12 | 53.28 | 5.18 | 1.49657 / 81.8 | element 7 |
| 13 | 573.096 | 0.2 | air |  |
| 14 | 83.347 | 1.66 | 1.72867 / 31.6 | element 8 |
| 15 | 41.846 | 4.81 | 1.49646 / 82 | element 9 |
| 16 | -192.971 | 3.22 | air |  |
| 17 | -114.979 | 1.79 | 1.83247 / 44.5 | element 10 |
| 18 | 50.915 | 2.15 | air |  |
| 19 | -223.379 | 3.31 | 1.92295 / 18.9 | element 11 |
| 20 | -44.681 | 1.83 | 1.81604 / 46.6 | element 12 |
| 21 | 127.282 | 8.49 | air |  |
| 22 | 77.085 | 1.94 | 1.92304 / 18.9 | element 13 |
| 23 | 44.719 | 3.4 | air |  |
| 24 | 103.431 | 5.56 | 1.58313 / 59.4 | element 14 |
| 25 | -48.136 | 1.9 | air | asphere |
| 26 | 54.356 | 7.37 | 1.51182 / 79.1 | element 15 |
| 27 | -52.471 | 6.13 | air |  |
| 28 | 96.467 | 4.64 | 1.67561 / 37.6 | element 16 |
| 29 | -81.492 | 1.83 | air |  |
| 30 | -452.895 | 1.96 | 1.75157 / 52.4 | element 17 |
| 31 | 34.783 | 3.03 | air |  |
| 32 | -129.503 | 1.9 | 1.58313 / 59.4 | element 18 |
| 33 | 1706.616 | 2 | air | asphere |
| 34 | 399.529 | 1.97 | 1.92299 / 18.9 | element 19 |
| 35 | 45.522 | 5.72 | air |  |
| 36 | -53.165 | 5.21 | 1.88389 / 20.4 | element 20 |
| 37 | -25 | 3.72 | 1.72881 / 54.7 | element 21 |
| 38 | -859.778 | 2.84 | air |  |
| 39 | 41.728 | 5.97 | 1.50919 / 61.2 | element 22 |
| 40 | 491.906 | 31.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | 2.25167E-06 | -7.24813E-10 | 0 | 0 |
| 33 | 0 | 6.25777E-06 | 8.45846E-09 | 1.75823E-11 | -8.69122E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.93 | mm | 0.72 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.1 | mm | 0.124 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.86 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
