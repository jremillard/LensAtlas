# Zoom lens, 15 elements, 8.05 to 15.21 mm, f/3.79 to 4.59

- lens: US11194137B2/data-2
- source: US11194137B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.05 to 15.21
- f_number: 3.79 to 4.59
- half_field_deg: 88.65 to 90.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 15 elements and 2 aspheric surfaces. The focal length is 8.05 to 15.21 mm at
f/3.79 to 4.59, with a half field of 88.65 to 90.25 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d28 |
|---|---|---|---|---|---|
| 1 | 8.05 | 3.79 | 88.65 | 21.89 | 21.01 |
| 2 | 15.21 | 4.59 | 90.25 | 5.61 | 35.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.936 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 12.536 | 11.83 | air |  |
| 3 | 162.258 | 1.2 | 1.76385 / 48.5 | element 2 |
| 4 | 30.248 | 5.02 | air |  |
| 5 | -46.631 | 1 | 1.76385 / 48.5 | element 3 |
| 6 | 42.873 | 0.15 | air |  |
| 7 | 30.728 | 4.96 | 1.7876 / 23.4 | element 4 |
| 8 | -37.223 | 2.13 | air |  |
| 9 | -32.812 | 1 | 1.68893 / 31.1 | element 5, asphere |
| 10 | -157.802 | d10 | air |  |
| 11 | infinity | 1.58 | air |  |
| 12 | 24.858 | 3.81 | 1.60342 / 38 | element 6 |
| 13 | -9.286 | 0.6 | 1.90315 / 29.8 | element 7 |
| 14 | -78.312 | 0.5 | air |  |
| 15 | 34.215 | 2.97 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -14.358 | 1.97 | air |  |
| 17 | infinity | 2.23 | air | stop |
| 18 | 32.205 | 1.61 | 1.80809 / 22.8 | element 9 |
| 19 | -61.211 | 0.5 | 1.8044 / 39.6 | element 10 |
| 20 | 15.056 | 2.54 | air |  |
| 21 | -29.004 | 0.6 | 1.85478 / 24.8 | element 11 |
| 22 | 20.886 | 4.06 | 1.5927 / 35.3 | element 12 |
| 23 | -28.837 | 0.15 | air |  |
| 24 | 283.566 | 1.89 | 1.5927 / 35.3 | element 13 |
| 25 | -125.496 | 0.15 | air |  |
| 26 | 23.175 | 0.9 | 1.83481 / 42.7 | element 14 |
| 27 | 14.669 | 5.1 | 1.59522 / 67.7 | element 15 |
| 28 | -709.918 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.73829E-07 | 5.15267E-08 | -4.3438E-10 | 3.47894E-12 |
| 15 | 0 | -6.78871E-05 | 1.91141E-07 | -4.72531E-09 | 6.39557E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0322 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.01 | mm | 0.084 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 88.65 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.21 | mm | 0.0608 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.69 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 21.64 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
