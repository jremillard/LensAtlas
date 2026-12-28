# Zoom lens, 12 elements, 100.01 to 350.01 mm, f/5.8 to 8

- lens: US12372764B2/example-4
- source: US12372764B2
- example: Numerical Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100.01 to 350.01
- f_number: 5.8 to 8
- half_field_deg: 12.21 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 100.01 to 350.01 mm at
f/5.8 to 8, with a half field of 12.21 to 3.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100.01 | 5.8 | 12.21 | 20.44 | 36.85 | 17.18 | 11.26 | 10 | 48.68 |
| 2 | 181.05 | 7.02 | 6.81 | 54.13 | 20.92 | 11.36 | 8.69 | 38.5 | 44.5 |
| 3 | 350.01 | 8 | 3.54 | 91.63 | 3.19 | 4.88 | 1 | 75.05 | 39.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.194 | 3.32 | 1.48749 / 70.2 | element 1 |
| 2 | 556.213 | 0.15 | air |  |
| 3 | 169.321 | 1.9 | 1.6134 / 44.3 | element 2 |
| 4 | 59.78 | 7.39 | 1.497 / 81.5 | element 3 |
| 5 | -492.395 | d5 | air |  |
| 6 | -250.411 | 1 | 1.755 / 52.3 | element 4 |
| 7 | 25.858 | 2.85 | 2.0509 / 26.9 | element 5 |
| 8 | 43.298 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 31.879 | 4.94 | 1.497 / 81.5 | element 6 |
| 11 | 131.83 | 9.29 | air |  |
| 12 | -30.439 | 1.3 | 2.00069 / 25.5 | element 7 |
| 13 | -43.792 | d13 | air |  |
| 14 | 35.88 | 4.3 | 1.497 / 81.5 | element 8 |
| 15 | -37.877 | 8 | air |  |
| 16 | -26.275 | 2.5 | 1.6804 / 18.1 | element 9, asphere |
| 17 | -29.773 | d17 | air | asphere |
| 18 | -176.955 | 2.56 | 2.00069 / 25.5 | element 10 |
| 19 | -29.993 | 0.95 | 1.83481 / 42.7 | element 11 |
| 20 | 32.008 | d20 | air |  |
| 21 | 44.117 | 4 | 1.48749 / 70.2 | element 12 |
| 22 | 78.183 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -5.75946E-05 | 5.33432E-08 | 7.02179E-10 | -4.69444E-12 | 1.5306E-14 |
| 17 | 0 | -4.17692E-05 | 6.39652E-08 | 6.52144E-10 | -5.41304E-12 | 1.71572E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.01 | mm | 0.4 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.68 | mm | 0.195 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 181.05 | mm | 0.724 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.5 | mm | 0.178 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.81 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 350.01 | mm | 1.4 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.84 | mm | 0.175 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 22.1491): the printed height is that without distortion.
