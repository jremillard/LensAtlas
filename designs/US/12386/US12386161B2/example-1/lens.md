# Camera lens, 14 elements, 84 mm, f/1.44

- lens: US12386161B2/example-1
- source: US12386161B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84
- f_number: 1.44
- half_field_deg: 14.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the same including five lens units of +−++− or +−−+− refractive powers". It has 14 elements
and 4 aspheric surfaces. The focal length is 84 mm at f/1.44, with a half field of 14.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.785 | 4.68 | 1.76385 / 48.5 | element 1 |
| 2 | 172.845 | 0.2 | air |  |
| 3 | 63.371 | 5.95 | 1.497 / 81.5 | element 2 |
| 4 | 170.333 | 0.2 | air |  |
| 5 | 54.7 | 13.38 | 1.497 / 81.5 | element 3 |
| 6 | -89.309 | 1.6 | 1.834 / 37.2 | element 4 |
| 7 | 115.572 | 4.26 | air |  |
| 8 | 686.201 | 3.52 | 1.94594 / 18 | element 5 |
| 9 | -143.362 | 0.2 | air |  |
| 10 | 457.173 | 1.4 | 1.673 / 38.3 | element 6 |
| 11 | 36.221 | 13.31 | air |  |
| 12 | infinity | 4.29 | air | stop |
| 13 | -68.576 | 1.4 | 1.72825 / 28.5 | element 7 |
| 14 | 34.701 | 9.22 | 1.8707 / 40.7 | element 8 |
| 15 | -101.27 | 5.79 | air |  |
| 16 | 40.392 | 4.86 | 1.72916 / 54.7 | element 9 |
| 17 | 192.612 | 1.4 | 1.6727 / 32.1 | element 10 |
| 18 | 76.112 | 2.5 | air |  |
| 19 | 206.498 | 5.26 | 1.85135 / 40.1 | element 11, asphere |
| 20 | -91.873 | 1 | air | asphere |
| 21 | 75.769 | 4.06 | 1.92286 / 20.9 | element 12 |
| 22 | -274.316 | 1.2 | 1.77047 / 29.7 | element 13 |
| 23 | 29.541 | 8.48 | air |  |
| 24 | -73.133 | 3.03 | 1.58313 / 59.4 | element 14, asphere |
| 25 | -253.666 | 16.31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -9.07618E-06 | -6.11165E-09 | -1.04661E-11 |
| 20 | 0 | -5.22186E-06 | -4.28155E-09 | -8.68689E-12 |
| 24 | 0 | -2.2598E-05 | 2.4383E-08 | -3.1325E-11 |
| 25 | 0 | -2.22797E-05 | 2.16423E-08 | -1.32136E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.31 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.44 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
