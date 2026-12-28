# Zoom lens, 14 elements, 3.35 to 38.2 mm, f/1.85 to 3.5

- lens: US8526121B2/example-2
- source: US8526121B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 38.2
- f_number: 1.85 to 3.5
- half_field_deg: 42.11 to 4.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 3.35 to 38.2 mm at
f/1.85 to 3.5, with a half field of 42.11 to 4.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 1.85 | 42.11 | 0.5 | 32.88 | 10.19 | 5.9 | 3.52 |
| 2 | 16.31 | 3.07 | 10.52 | 23.04 | 10.34 | 2.28 | 10.22 | 7.1 |
| 3 | 38.2 | 3.5 | 4.53 | 31.08 | 2.3 | 2.17 | 10.5 | 6.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.101 | 1.35 | 1.90721 / 27.9 | element 1 |
| 2 | 37.844 | 1.82 | air |  |
| 3 | 42.833 | 3.36 | 1.48749 / 70.4 | element 2 |
| 4 | 530.218 | 0.18 | air |  |
| 5 | 126.072 | 0.55 | 1.90942 / 25.4 | element 3 |
| 6 | 63.15 | 4.15 | 1.883 / 40.8 | element 4 |
| 7 | -62.932 | 0.18 | air |  |
| 8 | 39.838 | 3.57 | 1.883 / 40.8 | element 5 |
| 9 | 343.83 | d9 | air |  |
| 10 | 68.427 | 0.7 | 1.91316 / 23.6 | element 6 |
| 11 | 7.135 | 2.5 | air |  |
| 12 | -42.334 | 0.6 | 1.90253 / 31.7 | element 7 |
| 13 | 22.079 | 1.77 | air |  |
| 14 | -12.259 | 1.44 | 1.88294 / 40.8 | element 8 |
| 15 | -30.772 | 0.1 | air |  |
| 16 | 53.054 | 2.28 | 1.92286 / 18.9 | element 9 |
| 17 | -16.86 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 10.555 | 3.12 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -64.128 | 6.34 | air | asphere |
| 21 | 59.706 | 1 | 1.79088 / 23.2 | element 11 |
| 22 | 7.065 | 1.1 | air |  |
| 23 | 8.61 | 4.43 | 1.58313 / 59.4 | element 12, asphere |
| 24 | -500 | d24 | air |  |
| 25 | 9.655 | 3.31 | 1.48749 / 70.4 | element 13 |
| 26 | -14.871 | 1.1 | 1.92286 / 18.9 | element 14 |
| 27 | -30.439 | d27 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.14768 | -7.21471E-05 | 4.71537E-09 | -2.68497E-09 |
| 20 | 0 | 4.26534E-05 | 4.8745E-07 | 0 |
| 23 | -0.25524 | -5.41365E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.11 deg, position 1 | 3.03 | mm | 0.0606 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.31 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.52 deg, position 2 | 3.03 | mm | 0.0606 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.2 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.53 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.60521): the printed height is that without distortion.
