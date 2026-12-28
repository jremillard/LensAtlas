# Camera lens, 15 elements, 84 mm, f/1.44

- lens: US12386161B2/example-5
- source: US12386161B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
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
having the same including five lens units of +−++− or +−−+− refractive powers". It has 15 elements
and 2 aspheric surfaces. The focal length is 84 mm at f/1.44, with a half field of 14.44 degrees.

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
| 1 | 90.525 | 4.22 | 1.76385 / 48.5 | element 1 |
| 2 | 209.644 | 0.2 | air |  |
| 3 | 61.314 | 6.71 | 1.59522 / 67.7 | element 2 |
| 4 | 204.455 | 0.2 | air |  |
| 5 | 50.907 | 12.2 | 1.497 / 81.5 | element 3 |
| 6 | -130.72 | 1.6 | 1.8061 / 33.3 | element 4 |
| 7 | 72.226 | 3.99 | air |  |
| 8 | 155.728 | 3.81 | 1.94594 / 18 | element 5 |
| 9 | -273.024 | 0.2 | air |  |
| 10 | 493.162 | 1.4 | 1.673 / 38.3 | element 6 |
| 11 | 34.6 | 13.37 | air |  |
| 12 | infinity | 1.57 | air | stop |
| 13 | 323.382 | 1.4 | 1.73465 / 28.3 | element 7 |
| 14 | 24.447 | 6.95 | 1.8707 / 40.7 | element 8 |
| 15 | 86.688 | 6.2 | air |  |
| 16 | 37.184 | 4.58 | 1.90043 / 37.4 | element 9 |
| 17 | 282.676 | 1.4 | 1.68167 / 31.4 | element 10 |
| 18 | 38.658 | 3.09 | air |  |
| 19 | 86.149 | 6 | 1.85135 / 40.1 | element 11, asphere |
| 20 | -89.241 | 1 | air | asphere |
| 21 | 355.236 | 5.36 | 2.00069 / 25.5 | element 12 |
| 22 | -41.762 | 1.2 | 1.77047 / 29.7 | element 13 |
| 23 | 32.53 | 9.05 | air |  |
| 24 | -28.121 | 1.2 | 1.85478 / 24.8 | element 14 |
| 25 | -48.897 | 0.15 | air |  |
| 26 | 207.303 | 4.46 | 2.001 / 29.1 | element 15 |
| 27 | -93.322 | 13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -1.35818E-05 | -1.76204E-08 | -5.55965E-11 |
| 20 | 0 | -9.59369E-06 | -1.3257E-08 | -3.11565E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13 | mm | 0.052 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.44 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.8448): the printed height is that without distortion.
