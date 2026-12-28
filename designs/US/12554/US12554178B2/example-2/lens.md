# Telephoto lens, 20 elements, 179.86 mm, f/3.6

- lens: US12554178B2/example-2
- source: US12554178B2
- example: Numerical Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.86
- f_number: 3.6
- half_field_deg: 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 20 elements and 4 aspheric surfaces. The focal length is 179.86 mm at f/3.6, with a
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
| 1 | 136.089 | 5.05 | 1.48749 / 70.2 | element 1 |
| 2 | -389.025 | 2.02 | air |  |
| 3 | 72.988 | 5.29 | 1.497 / 81.5 | element 2 |
| 4 | 389.581 | 2.03 | air |  |
| 5 | 47.577 | 7.39 | 1.497 / 81.5 | element 3 |
| 6 | -1571.141 | 1.96 | 1.73623 / 54 | element 4 |
| 7 | 37.966 | 44.46 | air |  |
| 8 | 38.764 | 4.87 | 1.497 / 81.5 | element 5 |
| 9 | -1245.436 | 0.2 | air |  |
| 10 | 73.334 | 1.32 | 1.74071 / 53.5 | element 6 |
| 11 | 25.419 | 4.98 | 1.497 / 81.5 | element 7 |
| 12 | 2315.989 | 2.88 | air |  |
| 13 | infinity | 3.07 | air | stop |
| 14 | -156.211 | 1.73 | 1.8153 / 46.8 | element 8 |
| 15 | 38.21 | 2.46 | air |  |
| 16 | -73.964 | 1.86 | 1.72885 / 54.8 | element 9 |
| 17 | 54.561 | 3.14 | 1.89883 / 19.6 | element 10 |
| 18 | -443.151 | 11.26 | air |  |
| 19 | 140.17 | 1.88 | 1.92318 / 18.9 | element 11 |
| 20 | 70.989 | 1.93 | air |  |
| 21 | 78.105 | 1.85 | 1.8467 / 23.8 | element 12 |
| 22 | 62.149 | 6.67 | 1.58313 / 59.4 | element 13 |
| 23 | -34.338 | 1.83 | air | asphere |
| 24 | 38.026 | 8.6 | 1.497 / 81.5 | element 14, asphere |
| 25 | -36.702 | 1.74 | air | asphere |
| 26 | -68.602 | 2.94 | 1.61671 / 37.3 | element 15 |
| 27 | -39.262 | 1.73 | 1.58313 / 59.4 | element 16 |
| 28 | 22.82 | 7.29 | air | asphere |
| 29 | -54.316 | 4.56 | 1.49681 / 81.8 | element 17 |
| 30 | 66.821 | 2.72 | air |  |
| 31 | 41.836 | 9.4 | 1.65966 / 33.2 | element 18 |
| 32 | -31.91 | 6.3 | 1.91663 / 31.6 | element 19 |
| 33 | 71.441 | 0.06 | air |  |
| 34 | 41.525 | 11.99 | 1.52629 / 50.6 | element 20 |
| 35 | 813.184 | 17.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.08438E-05 | -1.38407E-08 | 2.21357E-11 | -1.1339E-14 |
| 24 | 0 | 3.50524E-06 | 7.05381E-09 | -3.59642E-11 | 7.00151E-14 |
| 25 | 0 | 8.66648E-06 | 1.16632E-09 | -2.321E-11 | 5.45548E-14 |
| 28 | 0 | -1.60218E-05 | 4.0868E-08 | -1.19153E-10 | 1.38194E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.86 | mm | 0.719 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.69 | mm | 0.0899 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.86 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
