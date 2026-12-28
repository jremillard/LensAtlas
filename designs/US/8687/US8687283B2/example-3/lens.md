# Zoom lens, 11 elements, 5.28 to 68.7 mm, f/3.07 to 5.52

- lens: US8687283B2/example-3
- source: US8687283B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.28 to 68.7
- f_number: 3.07 to 5.52
- half_field_deg: 33.14 to 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 5.28 to 68.7 mm at f/3.07
to 5.52, with a half field of 33.14 to 2.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 5.28 | 3.07 | 33.14 | 0.61 | 18.81 | 8.78 | 5.1 |
| 2 | 24.95 | 4.42 | 7.87 | 10.75 | 3.8 | 17.15 | 11.63 |
| 3 | 68.7 | 5.52 | 2.88 | 15.69 | 0.3 | 29.99 | 2.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.137 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.417 | 4.63 | 1.497 / 81.5 | element 2 |
| 3 | 247.632 | 0.1 | air |  |
| 4 | 23.012 | 3.07 | 1.7725 / 49.6 | element 3 |
| 5 | 127.368 | d5 | air |  |
| 6 | 535.197 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 5.725 | 2.95 | air | asphere |
| 8 | -12.888 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 23.264 | 0.1 | air |  |
| 10 | 12.789 | 1.74 | 1.94595 / 18 | element 6 |
| 11 | -184.479 | 0.8 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | 0 | air |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 7.338 | 2.62 | 1.51633 / 64.1 | element 7, asphere |
| 17 | -286.656 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 12.657 | 0.6 | 1.85026 / 32.3 | element 8 |
| 20 | 6.713 | 1.45 | air |  |
| 21 | 13.577 | 3.57 | 1.51633 / 64.1 | element 9 |
| 22 | -8.617 | 0.6 | 1.834 / 37.2 | element 10 |
| 23 | -17.316 | d23 | air |  |
| 24 | 65.386 | 2.14 | 1.48749 / 70.2 | element 11, asphere |
| 25 | -27.466 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.453349 | -2.99311E-05 | -5.26233E-05 | 4.33313E-06 | -1.75089E-07 |
| 16 | -0.333003 | -7.12947E-05 | -2.40686E-06 | 4.24212E-08 | 0 |
| 17 | 894.41 | 4.1755E-05 | 0 | 0 | 0 |
| 24 | 0 | 3.6613E-05 | 2.9818E-07 | -4.38126E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.28 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.17 | mm | 0.00868 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.14 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.95 | mm | 0.0998 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.17 | mm | 0.0125 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.87 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 68.7 | mm | 0.275 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.17 | mm | 0.0344 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.88 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 2.16004): printed BF 2.17 is constant over zoom; the
  paraxial focus from the rounded spaces is 2.160.
- **Doubtful value** `ih_1` (calculated 3.03909): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 2.12604): printed BF 2.17 is constant over zoom; the
  paraxial focus from the rounded spaces is 2.126.
