# Zoom lens, 10 elements, 1.5 to 5.98 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-2
- source: US9715092B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.5 to 5.98
- f_number: 1.6 to 3.5
- half_field_deg: 111.01 to 38.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.5 to 5.98 mm
at f/1.6 to 3.5, with a half field of 111.01 to 38.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | 1.6 | 111.01 | 24.13 | 1.5 | 1.53 |
| 2 | 2.46 | 1.97 | 109.93 | 11.82 | 3.62 | 2.14 |
| 3 | 5.98 | 3.5 | 38.72 | 1.5 | 5.78 | 10.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.125 | 1.4 | 1.83481 / 42.7 | element 1 |
| 2 | 12.072 | 6.25 | air |  |
| 3 | 30.258 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 7.021 | 9.74 | air |  |
| 5 | -18.682 | 0.45 | 1.755 / 52.3 | element 3 |
| 6 | 17.046 | 0.15 | air |  |
| 7 | 15.215 | 2.94 | 1.95906 / 17.5 | element 4 |
| 8 | 140.545 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.429 | 5.87 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -32.047 | 2.37 | air | asphere |
| 12 | 50.275 | 0.4 | 1.84666 / 23.8 | element 6 |
| 13 | 8.936 | 2.34 | 1.497 / 81.5 | element 7 |
| 14 | -22.072 | 0.15 | air |  |
| 15 | 51.822 | 1.14 | 1.497 / 81.5 | element 8 |
| 16 | -20.144 | d16 | air |  |
| 17 | -53.135 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | 115.735 | d18 | air |  |
| 19 | 30.306 | 1.71 | 1.497 / 81.5 | element 10 |
| 20 | -23.347 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.179267 | -9.0083E-05 | -9.80669E-07 | 2.98779E-08 | -7.83349E-10 |
| 11 | 0 | 1.22119E-04 | -1.43231E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 2.46 | mm | 0.00984 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 5.98 | mm | 0.0239 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.72 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 2.4 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 4.78963): the printed spaces give BF 4.82 as stated (2.00 +
  2.00/1.51633 + 1.50); paraxial focus of the rounded data is 4.79.
