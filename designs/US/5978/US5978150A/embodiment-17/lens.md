# Camera lens, 18 elements, 14.9 to 98.1 mm, f/2 to 4

- lens: US5978150A/embodiment-17
- source: US5978150A
- example: Embodiment 17, in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.9 to 98.1
- f_number: 2 to 4
- half_field_deg: 20.24 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 14.9 to 98.1 mm at f/2 to 4, with a half field of 20.24 to 3.35
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 693.451 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2 | 20.24 | 1.089 | 41.25 | 1.129 | 11.595 | 39.72 |
| 2 | not given | not given | not given | 9.5 | 25.551 | 10.793 | 9.219 | 39.72 |
| 3 | not given | not given | not given | 11.611 | 20.929 | 14.258 | 8.264 | 39.72 |
| 4 | not given | not given | not given | 15.771 | 10.971 | 21.807 | 6.512 | 39.72 |
| 5 | not given | not given | not given | 16.638 | 7.716 | 26.386 | 4.322 | 39.72 |
| 6 | 98.1 | 4 | 3.35 | 16.87 | 5.549 | 30.75 | 1.893 | 39.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 52.027 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 30.5 | 7 | 1.6172 / 54 | element 2 |
| 5 | 131.933 | 0.2 | air |  |
| 6 | 33.143 | 5 | 1.62374 / 47.1 | element 3 |
| 7 | 94.758 | d7 | air |  |
| 8 | 38.096 | 1.1 | 1.713 / 53.9 | element 4 |
| 9 | 16.334 | 4.151 | air |  |
| 10 | 355.229 | 1.1 | 1.77279 / 49.5 | element 5 |
| 11 | 35.159 | 3.2 | air |  |
| 12 | -51.546 | 1.1 | 1.744 / 45 | element 6 |
| 13 | 29 | 4.7 | 1.80384 / 33.9 | element 7 |
| 14 | -99.982 | d14 | air |  |
| 15 | 59.846 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -30.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -44.528 | 0.2 | air |  |
| 18 | 30.3053 | 2.7 | 1.49782 / 82.5 | element 10 |
| 19 | 216.503 | d19 | air |  |
| 20 | 114.358 | 2.4 | 1.80518 / 25.3 | element 11 |
| 21 | -18 | 1 | 1.6516 / 58.5 | element 12 |
| 22 | 25.297 | 3.1 | air |  |
| 23 | -14.32 | 1 | 1.59319 / 67.9 | element 13 |
| 24 | -367.727 | d24 | air |  |
| 25 | -42.161 | 2 | 1.79668 / 45.4 | element 14 |
| 26 | -30.296 | 0.2 | air |  |
| 27 | -81.96 | 1.2 | 1.80518 / 25.3 | element 15 |
| 28 | 29.747 | 5.8 | 1.49782 / 82.5 | element 16 |
| 29 | -33.739 | 0.2 | air |  |
| 30 | 76.558 | 3.8 | 1.49782 / 82.5 | element 17 |
| 31 | -54.623 | 0.2 | air |  |
| 32 | 40.327 | 5.2 | 1.49782 / 82.5 | element 18 |
| 33 | -51.417 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 17 in text.md |
| f_6 | focal length | position 6 | 98.1 | mm | 0.392 | printed | lens table of Embodiment 17 in text.md |
| magnification_1 | magnification | position 1 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 17 in text.md |
| magnification_2 | magnification | position 2 | -0.04 |  | 0.0006 | printed | lens table of Embodiment 17 in text.md |
| magnification_3 | magnification | position 3 | -0.05 |  | 0.0006 | printed | lens table of Embodiment 17 in text.md |
| magnification_4 | magnification | position 4 | -0.08 |  | 0.0008 | printed | lens table of Embodiment 17 in text.md |
| magnification_5 | magnification | position 5 | -0.1 |  | 0.001 | printed | lens table of Embodiment 17 in text.md |
| magnification_6 | magnification | position 6 | -0.12 |  | 0.0012 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 7, 14, 19, 24 of the patent change from position to position. The object
  stays where it is.
- Position 6: the table prints 14.870 for d7 and 4.549 for d14. These are misprints of 16.870 and
  5.549. The four spaces of every other position add up to 55.06, these only to 52.06. With both,
  the object distance, the magnification of -0.120 and the focal length of 98.1 mm follow.
- The patent prints the focal length only for the two ends. The positions in between are named by
  their magnification.
