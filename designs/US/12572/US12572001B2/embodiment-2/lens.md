# Zoom lens, 13 elements, 15.45 to 29.15 mm, f/4.6 to 6.36

- lens: US12572001B2/embodiment-2
- source: US12572001B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 29.15
- f_number: 4.6 to 6.36
- half_field_deg: 49.88 to 36.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 15.45 to 29.15 mm at
f/4.6 to 6.36, with a half field of 49.88 to 36.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.6 | 49.88 | 24.84 | 2.86 | 9 | 1.2 |
| 2 | 20.53 | 5.27 | 45.31 | 12.64 | 4.14 | 7.72 | 7.19 |
| 3 | 29.15 | 6.36 | 36.58 | 1.2 | 6.51 | 5.35 | 16.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.485 | 1.8 | 2.001 / 29.1 | element 1 |
| 2 | 19.277 | 6.35 | air |  |
| 3 | 81.393 | 1.4 | 1.90043 / 37.4 | element 2 |
| 4 | 21.695 | 6.53 | air |  |
| 5 | -37.674 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 45.445 | 1.55 | air |  |
| 7 | 48.066 | 6.33 | 1.8061 / 33.3 | element 4 |
| 8 | -58.121 | d8 | air |  |
| 9 | 75.709 | 2.91 | 1.6393 / 44.9 | element 5 |
| 10 | -99.071 | 5 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | 90.807 | 1 | 1.804 / 46.5 | element 6 |
| 13 | 21.203 | 2.41 | 1.713 / 53.9 | element 7 |
| 14 | -125.965 | 2 | air |  |
| 15 | 14.434 | 3.39 | 1.48749 / 70.2 | element 8 |
| 16 | 47.619 | 3.38 | air |  |
| 17 | 40.616 | 1 | 1.90043 / 37.4 | element 9 |
| 18 | 10.473 | 5.52 | 1.497 / 81.5 | element 10 |
| 19 | -36.785 | d19 | air |  |
| 20 | -24.105 | 1.1 | 1.801 / 35 | element 11 |
| 21 | -332.736 | d21 | air |  |
| 22 | -50 | 3 | 1.5311 / 55.9 | element 12, asphere |
| 23 | -33.834 | d23 | air | asphere |
| 24 | -186.603 | 4.91 | 1.804 / 46.5 | element 13 |
| 25 | -45 | 13.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -3.17244E-05 | 2.39294E-07 | -2.65521E-09 | 1.39956E-11 |
| 23 | 0 | -7.7828E-06 | 1.77889E-07 | -9.23774E-10 | 4.78158E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.88 deg, position 1 | 18.34 | mm | 0.367 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.53 | mm | 0.0821 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.31 deg, position 2 | 20.75 | mm | 0.415 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 29.15 | mm | 0.117 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 36.58 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.3723), `ih_2` (calculated 18.9246), `ih_3` (calculated
  20.8764): the printed height is that without distortion.
