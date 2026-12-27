# Zoom lens, 9 elements, 4.62 to 52.64 mm, f/3.67 to 7.19

- lens: US10539785B2/example-5
- source: US10539785B2
- example: Numerical Example 5, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.62 to 52.64
- f_number: 3.67 to 7.19
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.62 to 52.64 mm
at f/3.67 to 7.19. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.62 | 3.67 | not given | 0.34 | 15.38 | 4.94 | 2.63 |
| 2 | 24.52 | 5.41 | not given | 11.69 | 2.97 | 7.06 | 7.66 |
| 3 | 52.64 | 7.19 | not given | 15.2 | 0.56 | 17.58 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.262 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 13.278 | 3.76 | 1.59201 / 67 | element 2 |
| 3 | -154.322 | d3 | air | asphere |
| 4 | -121.831 | 0.5 | 1.88202 / 37.2 | element 3, asphere |
| 5 | 5.695 | 2.47 | air | asphere |
| 6 | -31.357 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 19.113 | 0.05 | air |  |
| 8 | 9.552 | 1.31 | 1.95906 / 17.5 | element 5 |
| 9 | 29.113 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 4.835 | 1.45 | 1.59201 / 67 | element 6, asphere |
| 12 | -13.14 | 0.1 | air | asphere |
| 13 | 3.868 | 1.24 | 1.58144 / 40.8 | element 7 |
| 14 | 53.705 | 0.3 | 2.001 / 29.1 | element 8 |
| 15 | 3.101 | d15 | air |  |
| 16 | 10.66 | 1.72 | 1.60311 / 60.6 | element 9 |
| 17 | 92.498 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -206.794 | 6.57153E-06 | -6.93126E-09 | 2.42994E-11 |
| 4 | -3193.43 | -3.86449E-05 | 3.74941E-07 | -2.06972E-09 |
| 5 | -0.029878 | 2.58045E-04 | 1.93724E-06 | 1.60099E-07 |
| 11 | -0.389688 | -4.72376E-04 | -2.12855E-06 | 0 |
| 12 | -6.13957 | 7.76455E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.52 | mm | 0.0981 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.17 | mm | 0.0367 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 52.64 | mm | 0.211 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.73 | mm | 0.0263 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
