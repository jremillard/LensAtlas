# Camera lens, 19 elements, 17 to 112.4 mm, f/2.6 to 4.3

- lens: US5978150A/embodiment-5
- source: US5978150A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 17 to 112.4
- f_number: 2.6 to 4.3
- half_field_deg: 17.92 to 2.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 17 to 112.4 mm at f/2.6 to 4.3, with a half field of 17.92 to
2.83 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 794.086 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17 | 2.6 | 17.92 | 3.405 | 48.65 | 2.489 | 6.31 | 49.449 |
| 2 | not given | not given | not given | 6.65 | 43.57 | 4.837 | 5.796 | 49.449 |
| 3 | not given | not given | not given | 12.496 | 33.589 | 10.131 | 4.638 | 49.449 |
| 4 | not given | not given | not given | 16.845 | 25.257 | 14.979 | 3.773 | 49.449 |
| 5 | not given | not given | not given | 19.123 | 19.988 | 19.016 | 2.726 | 49.449 |
| 6 | 112.4 | 4.3 | 2.83 | 22.237 | 12.034 | 24.911 | 1.671 | 49.449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 99.583 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 39.261 | 6.9 | 1.62374 / 47.1 | element 2 |
| 5 | -335.344 | 0.2 | air |  |
| 6 | 33.85 | 4.6 | 1.65844 / 50.8 | element 3 |
| 7 | 78.216 | d7 | air |  |
| 8 | 52.841 | 1 | 1.74443 / 49.5 | element 4 |
| 9 | 20.153 | 4.5 | air |  |
| 10 | -62.504 | 1 | 1.77279 / 49.5 | element 5 |
| 11 | 37.515 | 0.2 | air |  |
| 12 | 23.622 | 4.8 | 1.80518 / 25.3 | element 6 |
| 13 | 500 | 1 | 1.744 / 45.3 | element 7 |
| 14 | 24.406 | d14 | air |  |
| 15 | 77.436 | 3.2 | 1.49782 / 82.5 | element 8 |
| 16 | -19.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -30.337 | 0.2 | air |  |
| 18 | 32.435 | 2.8 | 1.49782 / 82.5 | element 10 |
| 19 | -472.313 | d19 | air |  |
| 20 | -64.184 | 2.7 | 1.80518 / 25.3 | element 11 |
| 21 | -17 | 1 | 1.62041 / 60.1 | element 12 |
| 22 | 49.02 | 3.5 | air |  |
| 23 | -15.418 | 1 | 1.74443 / 49.5 | element 13 |
| 24 | 15.3 | 3.2 | 1.79504 / 28.6 | element 14 |
| 25 | -272.887 | d25 | air |  |
| 26 | -41.768 | 2.1 | 1.79668 / 45.4 | element 15 |
| 27 | -28.23 | 0.2 | air |  |
| 28 | -80.47 | 1 | 1.80518 / 25.3 | element 16 |
| 29 | 29.443 | 5 | 1.49782 / 82.5 | element 17 |
| 30 | -28.89 | 0.2 | air |  |
| 31 | 56.211 | 3.9 | 1.49782 / 82.5 | element 18 |
| 32 | -60.103 | 0.2 | air |  |
| 33 | 144.157 | 3.8 | 1.49782 / 82.5 | element 19 |
| 34 | -40.06 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | lens table of Embodiment 5 in text.md |
| f_6 | focal length | position 6 | 112.4 | mm | 0.45 | printed | lens table of Embodiment 5 in text.md |
| magnification_1 | magnification | position 1 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 5 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 5 in text.md |
| magnification_3 | magnification | position 3 | -0.04 |  | 0.0006 | printed | lens table of Embodiment 5 in text.md |
| magnification_4 | magnification | position 4 | -0.06 |  | 0.0006 | printed | lens table of Embodiment 5 in text.md |
| magnification_5 | magnification | position 5 | -0.08 |  | 0.0008 | printed | lens table of Embodiment 5 in text.md |
| magnification_6 | magnification | position 6 | -0.12 |  | 0.0012 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 7, 14, 19, 25 of the patent change from position to position. The object
  stays where it is.
- The patent prints the focal length only for the two ends. The positions in between are named by
  their magnification.
