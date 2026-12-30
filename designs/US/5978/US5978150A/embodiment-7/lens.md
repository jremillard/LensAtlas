# Camera lens, 19 elements, 14.9 to 101.8 mm, f/2 to 3.8

- lens: US5978150A/embodiment-7
- source: US5978150A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.9 to 101.8
- f_number: 2 to 3.8
- half_field_deg: 20.25 to 3.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 14.9 to 101.8 mm at f/2 to 3.8, with a half field of 20.25 to
3.33 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 693.295 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2 | 20.25 | 0.244 | 43.831 | 1.598 | 10.295 | 39.671 |
| 2 | not given | not given | not given | 3.118 | 38.671 | 4.685 | 9.495 | 39.671 |
| 3 | not given | not given | not given | 8.655 | 28.133 | 11.262 | 7.919 | 39.671 |
| 4 | not given | not given | not given | 10.766 | 23.51 | 14.727 | 6.964 | 39.671 |
| 5 | not given | not given | not given | 14.717 | 13.925 | 22.432 | 4.894 | 39.671 |
| 6 | 101.8 | 3.8 | 3.33 | 17.07 | 6.66 | 30.152 | 2.086 | 39.671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 51.026 | 1.5 | 1.80518 / 25.4 | element 1 |
| 4 | 30 | 8 | 1.62374 / 47.1 | element 2 |
| 5 | 448.606 | 0.2 | air |  |
| 6 | 39.234 | 4 | 1.65128 / 38.2 | element 3 |
| 7 | 81.032 | d7 | air |  |
| 8 | 46.818 | 1.2 | 1.717 / 48.1 | element 4 |
| 9 | 18.714 | 4 | air |  |
| 10 | 226.333 | 1.2 | 1.76684 / 46.8 | element 5 |
| 11 | 54.379 | 3 | air |  |
| 12 | -43.849 | 2.8 | 1.79668 / 45.4 | element 6 |
| 13 | -25 | 1.1 | 1.6968 / 55.6 | element 7 |
| 14 | -982.24 | d14 | air |  |
| 15 | 81.859 | 2.7 | 1.49782 / 82.6 | element 8 |
| 16 | -26.5 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | -35.246 | 0.2 | air |  |
| 18 | 29.453 | 2 | 1.49782 / 82.6 | element 10 |
| 19 | 125.3891 | d19 | air |  |
| 20 | -335.75 | 2 | 1.80518 / 25.4 | element 11 |
| 21 | -20 | 1 | 1.62041 / 60.1 | element 12 |
| 22 | 48.402 | 3.4 | air |  |
| 23 | -15.325 | 1 | 1.62041 / 60.1 | element 13 |
| 24 | 18.102 | 2.5 | 1.7552 / 27.6 | element 14 |
| 25 | 78.39 | d25 | air |  |
| 26 | -38.823 | 2 | 1.76684 / 46.8 | element 15 |
| 27 | -25.492 | 0.2 | air |  |
| 28 | -75.372 | 1 | 1.80518 / 25.4 | element 16 |
| 29 | 24.759 | 5.5 | 1.49782 / 82.6 | element 17 |
| 30 | -37.686 | 0.2 | air |  |
| 31 | 76.558 | 3.8 | 1.49782 / 82.6 | element 18 |
| 32 | -58.196 | 0.2 | air |  |
| 33 | 40.937 | 5.8 | 1.49782 / 82.6 | element 19 |
| 34 | -40.425 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 7 in text.md |
| f_6 | focal length | position 6 | 101.8 | mm | 0.407 | printed | lens table of Embodiment 7 in text.md |
| magnification_1 | magnification | position 1 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 7 in text.md |
| magnification_3 | magnification | position 3 | -0.04 |  | 0.0006 | printed | lens table of Embodiment 7 in text.md |
| magnification_4 | magnification | position 4 | -0.05 |  | 0.0006 | printed | lens table of Embodiment 7 in text.md |
| magnification_5 | magnification | position 5 | -0.08 |  | 0.0008 | printed | lens table of Embodiment 7 in text.md |
| magnification_6 | magnification | position 6 | -0.12 |  | 0.0012 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 7, 14, 19, 25 of the patent change from position to position. The object
  stays where it is.
- The patent prints the focal length only for the two ends. The positions in between are named by
  their magnification.
