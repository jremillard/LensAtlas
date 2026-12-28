# Wide-angle lens, 18 elements, 14.3 mm, f/1.44

- lens: US12366726B2/example-2
- source: US12366726B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.3
- f_number: 1.44
- half_field_deg: 56.53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus having the same". It has 18 elements and 4 aspheric surfaces. The focal length is 14.3 mm
at f/1.44, with a half field of 56.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.167 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 18.277 | 6.48 | air |  |
| 3 | 20.216 | 2 | 1.497 / 81.5 | element 2, asphere |
| 4 | 11.196 | 12.72 | air | asphere |
| 5 | -36.549 | 1.4 | 1.497 / 81.5 | element 3 |
| 6 | 96.566 | 4.36 | 1.85478 / 24.8 | element 4 |
| 7 | -51.541 | 2.45 | air |  |
| 8 | -24.329 | 1.2 | 1.94594 / 18 | element 5 |
| 9 | -89.671 | 2.38 | air |  |
| 10 | 228.445 | 4.67 | 1.90043 / 37.4 | element 6 |
| 11 | -40.827 | 1 | air |  |
| 12 | 290.73 | 1 | 1.84666 / 23.8 | element 7 |
| 13 | 37.037 | 5.59 | 1.70154 / 41.2 | element 8 |
| 14 | -89.055 | 1 | air |  |
| 15 | 50.578 | 3.46 | 1.94594 / 18 | element 9 |
| 16 | -1297.226 | 0.15 | air |  |
| 17 | 48.954 | 0.99 | 1.64769 / 33.8 | element 10 |
| 18 | 26.161 | 6.06 | air |  |
| 19 | -29.945 | 1 | 1.61293 / 37 | element 11 |
| 20 | -43.997 | 1 | air |  |
| 21 | infinity | 6 | air | stop |
| 22 | -228.377 | 0.8 | 1.6398 / 34.5 | element 12 |
| 23 | 70.06 | 0.15 | air |  |
| 24 | 29.85 | 9.75 | 1.497 / 81.5 | element 13 |
| 25 | -23.499 | 0.9 | 1.76182 / 26.5 | element 14 |
| 26 | -53.73 | 0.15 | air |  |
| 27 | 27.052 | 8.04 | 1.497 / 81.5 | element 15 |
| 28 | -77.884 | 6.86 | air |  |
| 29 | -9993.255 | 2.5 | 1.854 / 40.4 | element 16, asphere |
| 30 | 57.332 | 1 | air | asphere |
| 31 | 36.236 | 5.98 | 1.497 / 81.5 | element 17 |
| 32 | -224.962 | 1.2 | 1.85478 / 24.8 | element 18 |
| 33 | -839.098 | 13.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.25963E-05 | 3.69158E-08 | -1.11928E-10 | 7.18986E-14 |
| 4 | -1.51002 | 4.08082E-05 | -6.863E-08 | 5.70637E-11 | 0 |
| 29 | 0 | -1.96185E-05 | -7.39653E-08 | 2.56837E-10 | -5.67631E-13 |
| 30 | 0 | 1.28253E-05 | -3.74763E-08 | 3.47109E-10 | -7.18916E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.26 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
