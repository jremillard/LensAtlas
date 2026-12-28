# Telephoto lens, 17 elements, 118.66 mm, f/2.92

- lens: US11467385B2/example-8
- source: US11467385B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 118.66
- f_number: 2.92
- half_field_deg: 10.33
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 17 elements and one aspheric surface. The focal length is 118.66 mm at
f/2.92, with a half field of 10.33 degrees.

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
- Half field: 10.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.543 | 6.87 | 1.60342 / 38 | element 1 |
| 2 | -56.853 | 1.5 | 1.91082 / 35.3 | element 2 |
| 3 | -337.4 | 0.2 | air |  |
| 4 | 706.618 | 4.04 | 1.59282 / 68.6 | element 3 |
| 5 | -103.752 | 0.19 | air |  |
| 6 | 36.947 | 3.8 | 1.78472 / 25.7 | element 4 |
| 7 | 61.026 | 4.2 | air |  |
| 8 | 45.266 | 1.29 | 2.00069 / 25.5 | element 5 |
| 9 | 28.449 | 24.22 | air |  |
| 10 | 31.551 | 1.19 | 2.00069 / 25.5 | element 6 |
| 11 | 23.542 | 5.24 | 1.59522 / 67.7 | element 7 |
| 12 | 122.935 | 0.29 | air |  |
| 13 | 39.982 | 3.78 | 1.59522 / 67.7 | element 8 |
| 14 | -576.65 | 0.47 | air |  |
| 15 | infinity | 2.03 | air | stop |
| 16 | -46.435 | 1.2 | 1.8044 / 39.6 | element 9 |
| 17 | 30.267 | 3.88 | air |  |
| 18 | -2325.853 | 3.71 | 1.74077 / 27.8 | element 10 |
| 19 | -32.818 | 2.99 | 1.48749 / 70.2 | element 11 |
| 20 | -26.802 | 7.28 | air |  |
| 21 | -80.286 | 4.5 | 1.91082 / 35.3 | element 12 |
| 22 | -17.723 | 1.07 | 1.60342 / 38 | element 13 |
| 23 | 76.812 | 17.18 | air |  |
| 24 | -20.525 | 1.19 | 1.91082 / 35.3 | element 14 |
| 25 | -75.757 | 1.44 | 1.85896 / 22.7 | element 15 |
| 26 | -66.498 | 1.18 | air |  |
| 27 | 37.095 | 4 | 1.8081 / 22.8 | element 16, asphere |
| 28 | 55.754 | 4.51 | 1.51633 / 64.1 | element 17 |
| 29 | -314.637 | 22.22 | air |  |
| 30 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 27 | 0 | -7.61233E-06 | 7.2539E-09 | -5.55141E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 118.66 | mm | 0.475 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.67 | mm | 0.0947 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.33 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
