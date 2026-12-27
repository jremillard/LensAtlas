# Wide-angle lens, 9 elements, 16.48 mm, f/2.91

- lens: US12360339B2/embodiment-4
- source: US12360339B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 2.91
- half_field_deg: 48.31
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 9 elements and 2 aspheric surfaces. The focal length is 16.48 mm
at f/2.91, with a half field of 48.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.402 | 1.2 | 1.6516 / 58.5 | element 1 |
| 2 | 9.036 | 4.12 | air |  |
| 3 | 42.789 | 0.9 | 1.497 / 81.5 | element 2 |
| 4 | 13.075 | 1.5 | air |  |
| 5 | 53.278 | 1.58 | 1.91082 / 35.3 | element 3 |
| 6 | -3366.466 | 6.15 | air |  |
| 7 | infinity | 1.66 | air | stop |
| 8 | 30.996 | 6.92 | 1.83481 / 42.7 | element 4 |
| 9 | -8.459 | 0.87 | 1.90366 / 31.3 | element 5 |
| 10 | -16.835 | 4.39 | air |  |
| 11 | -17.793 | 0.93 | 1.68893 / 31.3 | element 6 |
| 12 | 17.113 | 7.09 | 1.618 / 63.4 | element 7 |
| 13 | -24.767 | 0.5 | air |  |
| 14 | -88.687 | 2.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | -49.891 | 6.99 | air | asphere |
| 16 | -37.109 | 3.65 | 1.60311 / 60.6 | element 9 |
| 17 | -22.451 | 13.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 3.20994E-05 | -1.17847E-06 | 5.68853E-09 | -3.19562E-11 | 1.1221E-14 |
| 15 | 0 | 1.04857E-04 | -6.86726E-07 | 1.82918E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.47 | mm | 0.0539 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
