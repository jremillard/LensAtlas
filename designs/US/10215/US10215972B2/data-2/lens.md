# Zoom lens, 17 elements, 18.56 to 145.41 mm, f/3.6 to 6.49

- lens: US10215972B2/data-2
- source: US10215972B2
- example: Numerical Value Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.56 to 145.41
- f_number: 3.6 to 6.49
- half_field_deg: 36.35 to 5.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 17 elements and 4 aspheric surfaces. The focal length is 18.56 to 145.41
mm at f/3.6 to 6.49, with a half field of 36.35 to 5.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d24 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.56 | 3.6 | 36.35 | 0.6 | 24.58 | 2.75 | 1.54 | 1.4 | 12.39 | 0.8 |
| 2 | 48.87 | 5.56 | 15.62 | 15.03 | 9.87 | 2.3 | 1.99 | 3.27 | 10.52 | 16.44 |
| 3 | 145.41 | 6.49 | 5.37 | 39.5 | 1.94 | 2.95 | 1.34 | 1.4 | 12.39 | 26.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.04 | 1.6 | 1.91082 / 35.3 | element 1 |
| 2 | 49.07 | 5.79 | 1.497 / 81.5 | element 2 |
| 3 | -423.769 | 0.15 | air |  |
| 4 | 45.509 | 4.82 | 1.59522 / 67.7 | element 3 |
| 5 | 332.437 | d5 | air |  |
| 6 | 86.952 | 1.1 | 1.95375 / 32.3 | element 4 |
| 7 | 13.484 | 5.75 | air |  |
| 8 | -31.46 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 70.614 | 0.15 | air |  |
| 10 | 28.24 | 4.95 | 1.84666 / 23.9 | element 6 |
| 11 | -32.556 | 0.7 | air |  |
| 12 | -21.847 | 0.85 | 1.6968 / 55.5 | element 7 |
| 13 | -120 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 13.204 | 4.34 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -61.87 | 0.99 | air | asphere |
| 17 | 25.887 | 1.13 | 1.83481 / 42.7 | element 9 |
| 18 | 12.752 | d18 | air |  |
| 19 | 23.617 | 0.6 | 1.90366 / 31.3 | element 10 |
| 20 | 12.334 | 3.07 | 1.6968 / 55.5 | element 11 |
| 21 | -186.31 | d21 | air |  |
| 22 | -407.535 | 3.18 | 1.51633 / 64.1 | element 12 |
| 23 | -11.485 | 0.79 | 2.00069 / 25.5 | element 13 |
| 24 | -16.338 | d24 | air |  |
| 25 | 69.672 | 1.63 | 1.89286 / 20.4 | element 14 |
| 26 | -69.673 | 0.7 | 1.74951 / 35.3 | element 15 |
| 27 | 15.57 | d27 | air |  |
| 28 | -13.58 | 1.8 | 1.5316 / 55.8 | element 16, asphere |
| 29 | -20.993 | d29 | air | asphere |
| 30 | -66.048 | 2.96 | 1.762 / 40.1 | element 17 |
| 31 | -31.014 | 10.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -3.7087E-05 | -9.063E-08 | 1.50901E-09 | 8.60362E-12 |
| 16 | 0 | 4.21568E-05 | -3.28652E-08 | 2.46762E-09 | 5.11535E-12 |
| 28 | 0 | -4.90424E-05 | -2.47272E-07 | 3.25583E-09 | 0 |
| 29 | 0 | -4.47195E-05 | -1.49024E-07 | 2.9348E-09 | -9.51658E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.56 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.65 | mm | 0.0426 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.35 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 48.87 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.65 | mm | 0.0426 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.62 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 145.41 | mm | 0.582 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.65 | mm | 0.0727 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.37 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 12.9776), `ih_2` (calculated 14.0185): the printed height
  is that without distortion.
