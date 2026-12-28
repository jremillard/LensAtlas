# Zoom lens, 13 elements, 5.18 to 78.22 mm, f/3.07 to 6.46

- lens: US8724231B2/example-3
- source: US8724231B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 78.22
- f_number: 3.07 to 6.46
- half_field_deg: 33.59 to 2.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.18 to 78.22 mm at
f/3.07 to 6.46, with a half field of 33.59 to 2.52 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.59 | 0.5 | 5.28 | 13.95 | 0.85 | 6.72 | 5.84 | 2.387421 |
| 2 | 22 | 4.84 | 8.89 | 9.2 | 4.8 | 2.68 | 12.1 | 3.77 | 8.81 | 2.396311 |
| 3 | 78.22 | 6.46 | 2.52 | 15.87 | 4.8 | 0.3 | 14.49 | 10.57 | 1.94 | 2.432481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.092 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.352 | 4.94 | 1.497 / 81.5 | element 2 |
| 3 | 245.625 | 0.1 | air |  |
| 4 | 21.016 | 3.15 | 1.7725 / 49.6 | element 3 |
| 5 | 103.274 | d5 | air |  |
| 6 | 86.233 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 6.606 | 3.12 | air | asphere |
| 8 | -15.055 | 0.6 | 2 / 40 | element 5 |
| 9 | 12.951 | 0.1 | air |  |
| 10 | 12.063 | 2.16 | 1.94595 / 18 | element 6 |
| 11 | -35.833 | d11 | air |  |
| 12 | infinity | 4.96 | air |  |
| 13 | -15.308 | 0.6 | 1.51633 / 64.1 | element 7 |
| 14 | -41.341 | d14 | air |  |
| 15 | 7.569 | 2.96 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -24.486 | 1 | air | asphere |
| 17 | infinity | 1 | air | stop |
| 18 | 10.632 | 0.6 | 1.84666 / 23.8 | element 9 |
| 19 | 5.868 | 1.41 | air |  |
| 20 | 9.638 | 3.56 | 1.60342 / 38 | element 10 |
| 21 | -9.408 | 0.6 | 1.8061 / 33.3 | element 11 |
| 22 | 715.065 | d22 | air |  |
| 23 | -30.828 | 0.7 | 1.7725 / 49.6 | element 12 |
| 24 | 19.534 | d24 | air |  |
| 25 | 10.933 | 3.46 | 1.48749 / 70.2 | element 13, asphere |
| 26 | -16.828 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.495519 | -1.74245E-04 | -9.8766E-06 | 2.61017E-07 | -1.56231E-08 |
| 15 | -0.455464 | -1.03451E-04 | -5.23921E-07 | -2.56549E-09 | 0 |
| 16 | -0.14248 | 1.02387E-04 | 0 | 0 | 0 |
| 25 | 0 | -1.56104E-04 | 1.29154E-07 | -8.67868E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3.44 | mm | 0.0688 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.89 deg, position 2 | 3.44 | mm | 0.0688 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 78.22 | mm | 0.313 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.52 deg, position 3 | 3.44 | mm | 0.0688 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.04326): the printed height is that without distortion.
