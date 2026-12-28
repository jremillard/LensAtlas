# Zoom lens, 8 elements, 3.69 to 17.48 mm, f/2.6 to 6.06

- lens: US8988782B2/example-1
- source: US8988782B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 17.48
- f_number: 2.6 to 6.06
- half_field_deg: 41.81 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 17.48 mm
at f/2.6 to 6.06, with a half field of 41.81 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.6 | 41.81 | 16.65 | 1.16 | 1.75 | 3.58 |
| 2 | 10.5 | 4.14 | 20.25 | 3.12 | 7.31 | 3.07 | 3.93 |
| 3 | 17.48 | 6.06 | 12.5 | 1 | 8.99 | 10.01 | 3.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7342.774 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.701 | 2.38 | air | asphere |
| 3 | 9.817 | 1.61 | 2.00272 / 19.3 | element 2 |
| 4 | 20.577 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.018 | 1.33 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -535.355 | 0.2 | air | asphere |
| 8 | 8.036 | 0.98 | 1.48749 / 70.2 | element 4 |
| 9 | 22.798 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.649 | 1.01 | air |  |
| 11 | -47.756 | 1.13 | 1.497 / 81.6 | element 6 |
| 12 | -6.296 | 0.5 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 18.641 | 0.7 | 1.55332 / 71.7 | element 7 |
| 15 | 9.415 | d15 | air | asphere |
| 16 | 33.595 | 1.58 | 1.6935 / 53.2 | element 8 |
| 17 | -17.415 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -266164000 | -1.38925E-04 | 2.20083E-06 | -2.71709E-08 | 1.29429E-10 |
| 2 | -1.62092 | 8.27763E-04 | -1.18601E-05 | 2.09054E-07 | -3.07898E-09 |
| 6 | -0.231028 | -2.08573E-04 | -1.2249E-05 | 1.34271E-06 | -2.61622E-07 |
| 7 | 41206.9 | 4.93781E-04 | -4.1515E-06 | -1.66184E-06 | 5.90758E-08 |
| 15 | 0.181266 | -1.34082E-05 | -4.339E-06 | -8.67249E-08 | 2.39791E-08 |
| 17 | -2.35402 | 2.14005E-04 | -9.57932E-06 | 2.40838E-07 | -7.781E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.25 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.48 | mm | 0.0699 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.84424), `ih_3` (calculated 3.99316): the printed height
  is that without distortion.
