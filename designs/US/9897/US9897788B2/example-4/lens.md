# Lens with several focus positions, 13 elements, 11.33 to 11.47 mm, f/4.11 to 4.12

- lens: US9897788B2/example-4
- source: US9897788B2
- example: Numerical Example 4, TABLE-US-00005 in text.md
- type: lens with several focus positions
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.33 to 11.47
- f_number: 4.11 to 4.12
- half_field_deg: 62.36 to 62.08
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Optical system, image
pickup apparatus, and optical device". It has 13 elements and 3 aspheric surfaces. The focal length
is 11.33 to 11.47 mm at f/4.11 to 4.12, with a half field of 62.36 to 62.08 degrees. The table gives
2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.11 | 62.36 | 6.64 | 11.05 | 0.15 | 38.9 |
| 2 | 11.47 | 4.12 | 62.08 | 7.51 | 10.17 | 0.65 | 38.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.472 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 20.529 | d2 | air |  |
| 3 | 16.217 | 2 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 7.495 | d4 | air | asphere |
| 5 | 19.913 | 1.2 | 1.497 / 81.5 | element 3 |
| 6 | 10.53 | 7.2 | air |  |
| 7 | -27.317 | 1 | 1.497 / 81.5 | element 4 |
| 8 | 18.279 | 0.59 | air |  |
| 9 | 17.002 | 4.25 | 1.801 / 35 | element 5 |
| 10 | -241.553 | 1.38 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | 21.986 | 3.71 | 1.65412 / 39.7 | element 6 |
| 13 | -24.055 | 0.8 | 1.84666 / 23.9 | element 7 |
| 14 | 147.424 | 6.78 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 22.64 | 0.8 | 1.83481 / 42.7 | element 8 |
| 17 | 6.462 | 6.44 | 1.6398 / 34.5 | element 9 |
| 18 | -6.327 | 0.8 | 1.91082 / 35.3 | element 10 |
| 19 | -50.287 | 0.15 | air |  |
| 20 | 83.033 | 4.53 | 1.497 / 81.5 | element 11 |
| 21 | -9.546 | d21 | air |  |
| 22 | -59.69 | 0.8 | 1.854 / 40.4 | element 12, asphere |
| 23 | 15.071 | 5.97 | 1.497 / 81.5 | element 13 |
| 24 | -16.9 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.418459 | -6.54388E-05 | 1.10873E-07 | -1.68832E-10 | 8.04951E-14 | 0 |
| 4 | -0.924148 | -2.90983E-05 | -5.03583E-07 | 3.75137E-09 | -1.63301E-11 | 3.81951E-14 |
| 22 | 0 | -8.79608E-06 | 2.1662E-07 | 1.37771E-09 | -4.20297E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.9 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.36 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.47 | mm | 0.0459 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.4 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 62.08 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.9505), `ih_2` (calculated 20.4291): the printed height
  is that without distortion.
