# Telephoto lens, 20 elements, 789.82 mm, f/5.88

- lens: US11300763B2/example-7
- source: US11300763B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 789.82
- f_number: 5.88
- half_field_deg: 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 20 elements and one aspheric surface. The focal length is 789.82 mm at f/5.88, with a half
field of 1.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.654 | 11.32 | 1.59349 / 67 | element 1, asphere |
| 2 | 2469.202 | 184.69 | air |  |
| 3 | 98.977 | 12.83 | 1.43387 / 95.1 | element 2 |
| 4 | -192.506 | 0.2 | air |  |
| 5 | -220.566 | 1.8 | 1.85478 / 24.8 | element 3 |
| 6 | 164.47 | 1 | air |  |
| 7 | 83.667 | 7.41 | 1.43387 / 95.1 | element 4 |
| 8 | 565.944 | 18.66 | air |  |
| 9 | 90.641 | 5.2 | 1.89286 / 20.4 | element 5 |
| 10 | 2008.811 | 0.41 | air |  |
| 11 | -10922.623 | 1.2 | 1.8042 / 46.5 | element 6 |
| 12 | 46.022 | 8.57 | 1.43875 / 94.7 | element 7 |
| 13 | 676.931 | 2 | air |  |
| 14 | 646.937 | 1.62 | 1.8042 / 46.5 | element 8 |
| 15 | 98.935 | 50.26 | air |  |
| 16 | infinity | 22 | air | stop |
| 17 | 207.606 | 2.09 | 1.43875 / 94.7 | element 9 |
| 18 | -167.383 | 1 | air |  |
| 19 | 103.573 | 2.85 | 2.00069 / 25.5 | element 10 |
| 20 | -153.956 | 1.76 | 1.72916 / 54.7 | element 11 |
| 21 | 42.557 | 2.86 | air |  |
| 22 | -79.511 | 1.62 | 1.72916 / 54.7 | element 12 |
| 23 | 92.583 | 2.5 | air |  |
| 24 | 59.043 | 2.74 | 1.62588 / 35.7 | element 13 |
| 25 | -388.216 | 2 | air |  |
| 26 | 138.802 | 4.36 | 1.66565 / 35.6 | element 14 |
| 27 | -35.745 | 1.2 | 1.59522 / 67.7 | element 15 |
| 28 | 52.963 | 0.2 | air |  |
| 29 | 49.235 | 5.06 | 1.66565 / 35.6 | element 16 |
| 30 | -45.137 | 1.2 | 1.94595 / 18 | element 17 |
| 31 | 554.146 | 2 | air |  |
| 32 | infinity | 2 | 1.51633 / 64.1 |  |
| 33 | infinity | 30.69 | air |  |
| 34 | 147.955 | 5.79 | 1.51742 / 52.4 | element 18 |
| 35 | -35.983 | 1.2 | 1.59522 / 67.7 | element 19 |
| 36 | -227.566 | 1.85 | air |  |
| 37 | -50.132 | 2 | 1.497 / 81.5 | element 20 |
| 38 | -99.04 | 82.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.52695E-10 | -2.94089E-14 | 6.84453E-19 | -4.68155E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 789.82 | mm | 3.16 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 82.9 | mm | 0.395 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.57 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
