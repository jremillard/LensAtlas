# Zoom lens, 18 elements, 18.54 to 194.16 mm, f/3.22 to 5.66

- lens: US9134512B2/embodiment-4
- source: US9134512B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 194.16
- f_number: 3.22 to 5.66
- half_field_deg: 36.36 to 4.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 18.54 to 194.16 mm at
f/3.22 to 5.66, with a half field of 36.36 to 4.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.22 | 36.36 | 1 | 23.28 | 2 | 15.82 | 2.15 | 36.33 |
| 2 | 49.15 | 4.22 | 15.52 | 27.02 | 12.13 | 7.55 | 8.52 | 2.44 | 48.94 |
| 3 | 194.16 | 5.66 | 4.02 | 53.04 | 0.99 | 13.09 | 1.23 | 1 | 63.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.956 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 57.843 | 9.2 | 1.497 / 81.5 | element 2 |
| 3 | -395.223 | 0.1 | air |  |
| 4 | 53.823 | 5.6 | 1.497 / 81.5 | element 3 |
| 5 | 259.317 | d5 | air |  |
| 6 | 55.974 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 19.148 | 4.7 | air |  |
| 8 | -72.361 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 25.866 | 3.2 | 1.68893 / 31.1 | element 6 |
| 10 | -239.696 | 1.9 | air |  |
| 11 | -33.205 | 1 | 1.83481 / 42.7 | element 7 |
| 12 | 24.506 | 2.5 | 1.84666 / 23.9 | element 8 |
| 13 | -136.787 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 28.747 | 3.2 | 1.713 / 53.9 | element 9 |
| 16 | -21.749 | 1 | 1.85026 / 32.3 | element 10 |
| 17 | -109.187 | d17 | air | asphere |
| 18 | -40.784 | 1.13 | 1.6516 / 58.5 | element 11 |
| 19 | 32.12 | 2.25 | 1.85026 / 32.3 | element 12 |
| 20 | 101.352 | d20 | air |  |
| 21 | 136.686 | 3.6 | 1.603 / 65.4 | element 13, asphere |
| 22 | -27.798 | 0.1 | air |  |
| 23 | 45.798 | 4.7 | 1.497 / 81.5 | element 14 |
| 24 | -24.721 | 1 | 1.8061 / 33.3 | element 15 |
| 25 | 340.461 | 0.1 | air |  |
| 26 | 50 | 3.5 | 1.603 / 65.4 | element 16 |
| 27 | -51.026 | d27 | air |  |
| 28 | 103.719 | 2 | 1.80809 / 22.8 | element 17 |
| 29 | -109.878 | 1.1 | 1.83481 / 42.7 | element 18 |
| 30 | 28.098 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 6.14631E-06 | 3.62393E-09 | -7.35936E-11 |
| 21 | 0 | -1.05962E-05 | -1.59212E-09 | 2.34394E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 49.15 | mm | 0.197 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 194.16 | mm | 0.777 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
