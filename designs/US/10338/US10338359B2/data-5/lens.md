# Zoom lens, 14 elements, 3.97 to 174.78 mm, f/1.65 to 4.9

- lens: US10338359B2/data-5
- source: US10338359B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.97 to 174.78
- f_number: 1.65 to 4.9
- half_field_deg: 38.6 to 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 3.97 to 174.78 mm at
f/1.65 to 4.9, with a half field of 38.6 to 1.05 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.97 | 1.65 | 38.6 | 0.6 | 30.79 | 6.39 | 4.22 | 1.98 |
| 2 | 43.52 | 3 | 4.21 | 25.19 | 6.2 | 1.18 | 8.88 | 2.53 |
| 3 | 174.78 | 4.9 | 1.05 | 30.59 | 0.8 | 0.6 | 1.9 | 10.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.851 | 1.3 | 1.85478 / 24.8 | element 1 |
| 2 | 37.27 | 4.94 | 1.497 / 81.5 | element 2 |
| 3 | 246.433 | 0.15 | air |  |
| 4 | 42.053 | 3.43 | 1.59522 / 67.7 | element 3 |
| 5 | 136.112 | 0.1 | air |  |
| 6 | 32.187 | 3.51 | 1.59522 / 67.7 | element 4 |
| 7 | 76.439 | d7 | air |  |
| 8 | 87.603 | 0.6 | 1.95375 / 32.3 | element 5 |
| 9 | 7.309 | 2.93 | air |  |
| 10 | 53.525 | 0.5 | 1.8515 / 40.8 | element 6 |
| 11 | 13.375 | 2.14 | air |  |
| 12 | -20.387 | 0.5 | 1.7725 / 49.6 | element 7 |
| 13 | 53.565 | 0.1 | air |  |
| 14 | 20.354 | 2.06 | 1.95906 / 17.5 | element 8 |
| 15 | -57.827 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.947 | 3.82 | 1.7645 / 49.1 | element 9, asphere |
| 18 | 440.738 | 3.86 | air |  |
| 19 | 27.425 | 0.45 | 2.001 / 29.1 | element 10 |
| 20 | 6.521 | 2.91 | 1.437 / 95.1 | element 11 |
| 21 | 18.605 | 1.01 | air |  |
| 22 | 7.681 | 3.66 | 1.497 / 81.5 | element 12, asphere |
| 23 | -12.855 | d23 | air | asphere |
| 24 | -56.321 | 0.4 | 1.95375 / 32.3 | element 13 |
| 25 | 7.732 | d25 | air |  |
| 26 | 18.313 | 1.95 | 1.84666 / 23.9 | element 14 |
| 27 | -17.525 | 2.28 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 |  |
| 29 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -1.10884 | 5.19322E-05 | -1.23956E-07 | 1.2216E-09 | -1.19281E-11 |
| 22 | 0.404079 | -5.157E-04 | -7.28653E-06 | 5.30036E-10 | -5.65112E-09 |
| 23 | -0.786419 | 2.38274E-05 | -3.52404E-06 | 9.78293E-10 | -1.11232E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.97 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 43.52 | mm | 0.174 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.21 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 174.78 | mm | 0.699 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.1 | mm | 0.0874 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.05 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.07066), `ih_2` (calculated 3.2896): the printed height is
  that without distortion.
