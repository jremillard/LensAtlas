# Zoom lens, 14 elements, 4.22 to 41.24 mm, f/1.85 to 3.5

- lens: US8526121B2/example-4
- source: US8526121B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.22 to 41.24
- f_number: 1.85 to 3.5
- half_field_deg: 35.66 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 4.22 to 41.24 mm at
f/1.85 to 3.5, with a half field of 35.66 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.22 | 1.85 | 35.66 | 0.5 | 29.36 | 9.13 | 9.64 |
| 2 | 17.48 | 3.07 | 9.83 | 20.07 | 9.79 | 3.68 | 15.08 |
| 3 | 41.24 | 3.5 | 4.2 | 27.04 | 2.82 | 4.08 | 14.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.176 | 1.35 | 1.767 / 30.6 | element 1 |
| 2 | 49.925 | 3.17 | air |  |
| 3 | 533.858 | 3.27 | 1.71756 / 55.1 | element 2 |
| 4 | -74.913 | 0.18 | air |  |
| 5 | 49.996 | 1.35 | 1.54745 / 43.1 | element 3 |
| 6 | 29.995 | 5.94 | 1.48749 / 70.4 | element 4 |
| 7 | -112.011 | 0.18 | air |  |
| 8 | 32.296 | 4.02 | 1.72916 / 54.7 | element 5 |
| 9 | 714.717 | d9 | air |  |
| 10 | 41.271 | 0.7 | 1.71142 / 55.3 | element 6 |
| 11 | 6.512 | 3.07 | air |  |
| 12 | -122.871 | 0.6 | 1.92286 / 18.9 | element 7 |
| 13 | -55.4 | 0.6 | air |  |
| 14 | -23.643 | 0.6 | 1.72916 / 54.7 | element 8 |
| 15 | 17.051 | 0.54 | air |  |
| 16 | 11.776 | 1.69 | 1.92286 / 18.9 | element 9 |
| 17 | 23.221 | d17 | air |  |
| 18 | infinity | 2.15 | air | stop |
| 19 | 11.229 | 2.8 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -1000 | 2.62 | air |  |
| 21 | 24.582 | 0.6 | 1.84666 / 23.9 | element 11 |
| 22 | 12 | 0.6 | air |  |
| 23 | 22.519 | 2.01 | 1.58313 / 59.4 | element 12, asphere |
| 24 | -500 | d24 | air |  |
| 25 | 14.491 | 3.23 | 1.51633 / 64.1 | element 13 |
| 26 | -10.716 | 0.6 | 1.84666 / 23.9 | element 14 |
| 27 | -20.786 | d27 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.114265 | -4.17527E-05 | -1.37092E-07 | -4.85474E-09 |
| 23 | -0.976842 | -6.57267E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.22 | mm | 0.0169 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.66 deg, position 1 | 3.03 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.48 | mm | 0.0699 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.83 deg, position 2 | 3.03 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.24 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.60487), `ih_2` (calculated 2.93588): the printed height
  is that without distortion.
