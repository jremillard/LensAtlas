# Zoom lens, 18 elements, 10.5 to 136.46 mm, f/2.85 to 4.6

- lens: US10095010B2/embodiment-9
- source: US10095010B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 136.46
- f_number: 2.85 to 4.6
- half_field_deg: 31.56 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 10.5 to 136.46
mm at f/2.85 to 4.6, with a half field of 31.56 to 3.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.5 | 2.85 | 31.56 | 1.24 | 2.77 | 34.47 | 9.44 | 6.35 | 12.74 |
| 2 | 47.86 | 4.1 | 8.8 | 23.93 | 0.8 | 13.75 | 3.07 | 16.74 | 8.72 |
| 3 | 136.46 | 4.6 | 3.11 | 33.66 | 3.14 | 1.69 | 1.23 | 12.42 | 14.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.108 | 1.73 | 1.9165 / 31.6 | element 1 |
| 2 | 42.051 | 8.04 | 1.43875 / 94.9 | element 2 |
| 3 | -319.896 | 0.15 | air |  |
| 4 | 72.152 | 3.26 | 1.43875 / 94.9 | element 3 |
| 5 | 416.653 | 0.13 | air |  |
| 6 | 43.712 | 5.02 | 1.76385 / 48.5 | element 4 |
| 7 | 1640.852 | d7 | air |  |
| 8 | -119.7 | 0.86 | 2.0033 / 28.3 | element 5 |
| 9 | 24.879 | d9 | air |  |
| 10 | -36.307 | 0.95 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 15.028 | 3.87 | air | asphere |
| 12 | -21.246 | 0.8 | 1.43875 / 94.9 | element 7 |
| 13 | 283.648 | 0.94 | air |  |
| 14 | 61.369 | 2.07 | 1.92286 / 18.9 | element 8 |
| 15 | -59.358 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 17.04 | 4.81 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -259.082 | 3.68 | air | asphere |
| 19 | -930.72 | 0.7 | 1.834 / 37.2 | element 10 |
| 20 | 19.555 | 0.46 | air |  |
| 21 | 27.336 | 3.33 | 1.43875 / 94.9 | element 11 |
| 22 | -29.161 | 0.8 | air |  |
| 23 | 20.401 | 0.58 | 1.95375 / 32.3 | element 12 |
| 24 | 14.589 | 3.38 | 1.48749 / 70.2 | element 13 |
| 25 | -92.685 | d25 | air |  |
| 26 | -101.76 | 2.7 | 1.84666 / 23.8 | element 14 |
| 27 | -12.555 | 0.58 | 1.7859 / 44.2 | element 15 |
| 28 | 24.211 | d28 | air |  |
| 29 | 33.495 | 6.04 | 1.48749 / 70.2 | element 16 |
| 30 | -14.418 | 0.77 | 2.00069 / 25.5 | element 17 |
| 31 | -41.798 | 0.17 | air |  |
| 32 | 40.341 | 4.48 | 1.48749 / 70.2 | element 18 |
| 33 | -25.641 | 7.99 | air |  |
| 34 | infinity | 1.45 | 1.51633 / 64.1 |  |
| 35 | infinity | 6.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.36968E-05 | -4.19034E-07 | 4.06008E-09 |
| 11 | 0 | -2.62604E-05 | -6.46769E-07 | 6.92358E-09 |
| 17 | 0 | -1.13595E-05 | -4.28085E-08 | 5.82192E-11 |
| 18 | 0 | 1.55704E-05 | -5.05319E-08 | 2.39408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.83 | mm | 0.0633 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.56 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 47.86 | mm | 0.191 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.83 | mm | 0.0633 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.8 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 136.46 | mm | 0.546 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.83 | mm | 0.0682 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.11 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.75869), `ih_2` (calculated 7.5799), `ih_3` (calculated
  7.60815): the printed height is that without distortion.
