# Zoom lens, 7 elements, 6.13 to 23.4 mm, f/2.06 to 5.12

- lens: US8736973B2/example-6
- source: US8736973B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.13 to 23.4
- f_number: 2.06 to 5.12
- half_field_deg: 33.59 to 11.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 6 aspheric surfaces. The focal length is 6.13 to 23.4 mm at
f/2.06 to 5.12, with a half field of 33.59 to 11.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.13 | 2.06 | 33.59 | 18.8 | 2.24 | 4.53 |
| 2 | 14.75 | 3.58 | 17.41 | 4.84 | 12.22 | 4.49 |
| 3 | 23.4 | 5.12 | 11.18 | 1.18 | 22.19 | 4.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22080.328 | 1.3 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.97 | 2.39 | air | asphere |
| 3 | 12.662 | 2.05 | 1.92286 / 18.9 | element 2 |
| 4 | 29.003 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.2 | air |  |
| 7 | 7.357 | 2.7 | 1.76414 / 49 | element 3, asphere |
| 8 | 234.691 | 0.2 | air | asphere |
| 9 | 8.484 | 1.6 | 1.883 / 40.8 | element 4 |
| 10 | 15.418 | 0.4 | 2.0196 / 21.5 | element 5 |
| 11 | 4.803 | 3.27 | air |  |
| 12 | 21.066 | 1.6 | 1.883 / 40.8 | element 6, asphere |
| 13 | 355.151 | 0.6 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 20.352 | 1.8 | 1.60311 / 60.6 | element 7 |
| 16 | -679.196 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -4.70631E-05 | 1.04642E-06 | -2.77812E-09 | -3.1245E-11 |
| 2 | -2.61951 | 6.42753E-04 | -8.02703E-06 | 1.75321E-07 | -1.54094E-09 |
| 7 | -0.338492 | -1.1718E-04 | -4.31284E-07 | -1.44974E-08 | -6.2805E-10 |
| 8 | 550.89 | -5.14414E-06 | 1.13152E-06 | -2.0719E-08 | -9.79771E-10 |
| 12 | -0.23799 | 4.47095E-06 | -2.0043E-06 | -3.45766E-07 | 5.64188E-09 |
| 13 | 849.156 | -2.73845E-06 | 1.16882E-06 | -6.21929E-07 | 4.25622E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.13 | mm | 0.0245 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.72 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 4.07 | mm | 0.0814 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14.75 | mm | 0.059 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.72 | mm | 0.00738 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.41 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.72 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.18 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 0.713071), `bf_2` (calculated 0.702055), `bf_3` (calculated
  0.672577): BF is the table's last distance (same at all positions); the paraxial focus from the
  rounded data and variable spaces differs slightly.
- **Doubtful values** `ih_1` (calculated 3.67132), `ih_2` (calculated 4.52373): the printed height
  is that without distortion.
