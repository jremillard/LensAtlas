# Zoom lens, 13 elements, 5.15 to 106.7 mm, f/2.87 to 5.96

- lens: US8169712B2/embodiment-2
- source: US8169712B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 106.7
- f_number: 2.87 to 5.96
- half_field_deg: 36.96 to 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image capturing
apparatus having the same". It has 13 elements and one aspheric surface. The focal length is 5.15 to
106.7 mm at f/2.87 to 5.96, with a half field of 36.96 to 2.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 36.96 | 0.7 | 32 | 10.85 | 4.48 | 0.429728 |
| 2 | 25 | 3.81 | 8.81 | 18.98 | 10.1 | 15.74 | 10.87 | 0.436405 |
| 3 | 106.7 | 5.96 | 2.08 | 28.04 | 1.5 | 40.44 | 3.53 | 0.424428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.461 | 1 | 1.92286 / 20.9 | element 1 |
| 2 | 33.762 | 4.78 | 1.497 / 81.6 | element 2 |
| 3 | -234.563 | 0.15 | air |  |
| 4 | 30.672 | 2.58 | 1.60311 / 60.7 | element 3 |
| 5 | 66.369 | d5 | air |  |
| 6 | 66.294 | 0.8 | 1.90366 / 31.3 | element 4 |
| 7 | 7.642 | 4.82 | air |  |
| 8 | -20.824 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 123.501 | 0.1 | air |  |
| 10 | 17.636 | 2.12 | 1.94595 / 18 | element 6 |
| 11 | -112.948 | 0.8 | 1.83481 / 42.7 | element 7 |
| 12 | 35.497 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 9.11 | 1.94 | 1.8047 / 40.9 | element 8, asphere |
| 15 | 300 | 0.37 | air |  |
| 16 | 12.263 | 1.9 | 1.497 / 81.6 | element 9 |
| 17 | -15.189 | 0.5 | 1.8061 / 33.3 | element 10 |
| 18 | 7.331 | 0.85 | air |  |
| 19 | 36.798 | 1.59 | 1.497 / 81.6 | element 11 |
| 20 | -17.021 | d20 | air |  |
| 21 | 12.184 | 2.08 | 1.48749 / 70.4 | element 12 |
| 22 | -67.112 | 0.6 | 1.76182 / 26.6 | element 13 |
| 23 | 81.839 | d23 | air |  |
| 24 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | -0.00282982 | -5.49988E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 106.7 | mm | 0.427 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
