# Camera lens, 17 elements, 14.9 to 84.6 mm, f/2 to 3.3

- lens: US5978150A/embodiment-11
- source: US5978150A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.9 to 84.6
- f_number: 2 to 3.3
- half_field_deg: 20.25 to 3.92
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 14.9 to 84.6 mm at f/2 to 3.3, with a half field of 20.25 to 3.92
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 692.653 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2 | 20.25 | 0.668 | 47.038 | 2.969 | 10.892 | 36.436 |
| 2 | not given | not given | not given | 4.082 | 41.533 | 5.625 | 10.327 | 36.436 |
| 3 | not given | not given | not given | 10.156 | 30.65 | 11.733 | 9.029 | 36.436 |
| 4 | not given | not given | not given | 12.582 | 25.725 | 14.906 | 8.354 | 36.436 |
| 5 | not given | not given | not given | 16.897 | 15.624 | 22.254 | 6.792 | 36.436 |
| 6 | 84.6 | 3.3 | 3.92 | 18.794 | 10.498 | 25.959 | 6.315 | 36.436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 85.41 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 36 | 6.5 | 1.6935 / 53.7 | element 2 |
| 5 | 527.982 | 0.2 | air |  |
| 6 | 35.131 | 4.5 | 1.67025 / 57.5 | element 3 |
| 7 | 92.773 | d7 | air |  |
| 8 | 47.12 | 1.2 | 1.713 / 53.9 | element 4 |
| 9 | 17.401 | 6 | air |  |
| 10 | -61.269 | 1.1 | 1.74443 / 49.5 | element 5 |
| 11 | 39.104 | 0.2 | air |  |
| 12 | 29.482 | 5 | 1.80518 / 25.3 | element 6 |
| 13 | -57 | 1 | 1.713 / 53.9 | element 7 |
| 14 | 37.047 | d14 | air |  |
| 15 | 113.398 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -23.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -38.083 | 0.2 | air |  |
| 18 | 32.99 | 2.6 | 1.49782 / 82.5 | element 10 |
| 19 | -171.883 | d19 | air |  |
| 20 | 40.14 | 1.1 | 1.62041 / 60.1 | element 11 |
| 21 | 19.46 | 3.6 | air |  |
| 22 | -15.33 | 1.1 | 1.6228 / 57 | element 12 |
| 23 | 22.151 | 2.6 | 1.80384 / 33.9 | element 13 |
| 24 | -395.459 | d24 | air |  |
| 25 | -87 | 3 | 1.79668 / 45.4 | element 14 |
| 26 | -39.074 | 0.2 | air |  |
| 27 | 142.592 | 3.8 | 1.49782 / 82.6 | element 15 |
| 28 | -36.972 | 0.2 | air |  |
| 29 | 52.338 | 6.5 | 1.49782 / 82.6 | element 16 |
| 30 | -19.939 | 1.5 | 1.80518 / 25.4 | element 17 |
| 31 | -38.778 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 11 in text.md |
| f_6 | focal length | position 6 | 84.6 | mm | 0.338 | printed | lens table of Embodiment 11 in text.md |
| magnification_1 | magnification | position 1 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 11 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 11 in text.md |
| magnification_3 | magnification | position 3 | -0.04 |  | 0.0006 | printed | lens table of Embodiment 11 in text.md |
| magnification_4 | magnification | position 4 | -0.05 |  | 0.0006 | printed | lens table of Embodiment 11 in text.md |
| magnification_5 | magnification | position 5 | -0.08 |  | 0.0008 | printed | lens table of Embodiment 11 in text.md |
| magnification_6 | magnification | position 6 | -0.1 |  | 0.001 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 7, 14, 19, 24 of the patent change from position to position. The object
  stays where it is.
- Surface 4: the patent prints a radius of 36.500. This is a misprint of 36.000: only then does the
  first group have the printed focal length of 58.837 mm, and the printed object distance and
  magnifications follow at all six positions.
- The patent prints the focal length only for the two ends. The positions in between are named by
  their magnification.
