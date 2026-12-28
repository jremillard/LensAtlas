# Zoom lens, 15 elements, 12.66 to 18.24 mm, f/4.64 to 5.44

- lens: US9377606B2/example-4
- source: US9377606B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.66 to 18.24
- f_number: 4.64 to 5.44
- half_field_deg: 47.11 to 36.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 15 elements and 3 aspheric surfaces. The focal length is 12.66 to 18.24 mm at
f/4.64 to 5.44, with a half field of 47.11 to 36.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d21 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.66 | 4.64 | 47.11 | 12.55 | 1 | 5.56 | 0.6 | 30.88 |
| 2 | 16.37 | 5.16 | 39.79 | 4.68 | 1.46 | 4.55 | 0.57 | 36.91 |
| 3 | 18.24 | 5.44 | 36.76 | 1.96 | 1.51 | 3.94 | 0.53 | 40.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.995 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 20.525 | 0.2 | air |  |
| 3 | 20.525 | 2.2 | 1.52996 / 55.8 | element 2 |
| 4 | 13.319 | 15.44 | air | asphere |
| 5 | -431.645 | 0.9 | 1.804 / 46.6 | element 3 |
| 6 | 12.788 | 4.23 | air |  |
| 7 | -27.672 | 0.8 | 1.43875 / 94.9 | element 4 |
| 8 | -50.804 | 0.15 | air |  |
| 9 | 25.46 | 3.01 | 1.8 / 29.8 | element 5 |
| 10 | -7092.378 | d10 | air |  |
| 11 | -58.261 | 1.43 | 1.48749 / 70.2 | element 6 |
| 12 | -29.878 | 1.44 | air |  |
| 13 | 25.253 | 0.8 | 1.91082 / 35.3 | element 7 |
| 14 | 10.706 | 3.96 | 1.59551 / 39.2 | element 8 |
| 15 | -34.577 | 2.22 | air |  |
| 16 | infinity | 2.13 | air | stop |
| 17 | -24.628 | 0.8 | 1.83481 / 42.7 | element 9 |
| 18 | 15.303 | 3.44 | 1.65844 / 50.9 | element 10 |
| 19 | -25.557 | 0.19 | air |  |
| 20 | 27.141 | 4.62 | 1.497 / 81.5 | element 11 |
| 21 | -17.792 | d21 | air |  |
| 22 | -38.831 | 0.6 | 1.6516 / 58.5 | element 12 |
| 23 | 79.759 | d23 | air |  |
| 24 | -121.211 | 1.2 | 1.52996 / 55.8 | element 13 |
| 25 | 378.042 | d25 | air | asphere |
| 26 | 113.565 | 0.8 | 1.91082 / 35.3 | element 14 |
| 27 | 23.771 | 4.3 | 1.55332 / 71.7 | element 15 |
| 28 | -22.352 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -6.29028E-06 | -3.11309E-08 | -1.05016E-10 | 5.20437E-14 | -3.03565E-15 |
| 25 | -0.475949 | -3.82214E-05 | -5.08157E-07 | -7.83186E-09 | 1.2299E-10 | -7.47246E-13 |
| 28 | 0 | 5.68874E-05 | 1.239E-07 | 1.4062E-08 | -1.4226E-10 | 7.39419E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.66 | mm | 0.0506 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 30.88 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.11 deg, position 1 | 13.63 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16.37 | mm | 0.0655 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.91 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.79 deg, position 2 | 13.63 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.24 | mm | 0.073 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.32 | mm | 0.161 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 36.76 deg, position 3 | 13.63 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 13.3461): the printed height is that without distortion.
