# Zoom lens, 8 elements, 11.33 to 21.57 mm, f/4.12 to 5.78

- lens: US10042144B2/embodiment-3
- source: US10042144B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 21.57
- f_number: 4.12 to 5.78
- half_field_deg: 50.2 to 32.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 8 elements
and 3 aspheric surfaces. The focal length is 11.33 to 21.57 mm at f/4.12 to 5.78, with a half field
of 50.2 to 32.23 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.12 | 50.2 | 13.32 | 7.3 | 6.54 |
| 2 | 16.52 | 4.95 | 39.47 | 4.99 | 7.05 | 10.65 |
| 3 | 21.57 | 5.78 | 32.23 | 0.8 | 6.65 | 14.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.655 | 1.5 | 1.816 / 46.6 | element 1 |
| 2 | 13.38 | 5.85 | air |  |
| 3 | 28.657 | 1.5 | 1.81 / 41 | element 2 |
| 4 | 10.44 | 4.21 | air | asphere |
| 5 | 13.448 | 3.5 | 1.92286 / 20.9 | element 3 |
| 6 | 18.945 | d6 | air |  |
| 7 | 20.125 | 2.9 | 1.81 / 41 | element 4, asphere |
| 8 | -11.173 | 0.8 | 1.80518 / 25.4 | element 5 |
| 9 | 89.402 | 1.2 | air |  |
| 10 | infinity | 1.12 | air | stop |
| 11 | -130.308 | 1.9 | 1.55332 / 71.7 | element 6 |
| 12 | -11.116 | d12 | air |  |
| 13 | -22.517 | 1.95 | 1.48749 / 70.2 | element 7 |
| 14 | -12.668 | 2.16 | air |  |
| 15 | -10.792 | 1.05 | 1.73077 / 40.5 | element 8, asphere |
| 16 | -25.626 | d16 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.64155 | 4.73916E-05 | 1.62737E-07 | 1.40008E-09 | -1.87105E-12 |
| 7 | 0 | -1.54189E-04 | 1.13336E-06 | -2.45846E-07 | 5.69124E-09 |
| 15 | 1.24378 | -1.46625E-05 | 3.23782E-06 | -8.79992E-08 | 2.0156E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.66 | mm | 0.0346 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.2 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.52 | mm | 0.0661 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.77 | mm | 0.0511 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.47 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.57 | mm | 0.0863 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.02 | mm | 0.0681 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.23 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.971): the printed height is that without distortion.
