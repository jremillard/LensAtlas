# Telephoto lens, 16 elements, 180 mm, f/4

- lens: US5825546A/embodiment-6
- source: US5825546A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 180
- f_number: 4
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Macro Photographic lens having long focal
length and vibration compensation". It has 16 elements with spherical surfaces only. The focal
length is 180 mm at f/4, with a half field of 6.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d5 | d8 | d14 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 180 | 4 | 6.85 | 6.4345 | 4.7626 | 43.3604 | 53.559347 |
| 2 | 431.933 | not given | not given | not given | 13.576 | 16.6651 | 31.4579 | 53.560916 |
| 3 | 244.0751 | not given | not given | not given | 6.4315 | 34.9099 | 13.2131 | 53.562296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.652 | 2.3 | 1.80454 / 39.6 | element 1 |
| 2 | 80 | 6.4 | 1.49782 / 82.6 | element 2 |
| 3 | -170.682 | 0.3 | air |  |
| 4 | 64.787 | 5.5 | 1.49782 / 82.6 | element 3 |
| 5 | 397.531 | d5 | air |  |
| 6 | 72.793 | 2.3 | 1.79631 / 40.9 | element 4 |
| 7 | 36.623 | 8.1 | 1.603 / 65.5 | element 5 |
| 8 | 529.679 | d8 | air |  |
| 9 | 168 | 1.8 | 1.6228 / 57 | element 6 |
| 10 | 28.834 | 4.6 | 1.80384 / 33.9 | element 7 |
| 11 | 56.808 | 3.45 | air |  |
| 12 | -96 | 3.7 | 1.80518 / 25.4 | element 8 |
| 13 | -55.097 | 1.8 | 1.62041 / 60.3 | element 9 |
| 14 | 45.762 | d14 | air |  |
| 15 | 730 | 1.8 | 1.73038 / 25.5 | element 10 |
| 16 | 80 | 5.5 | 1.62041 / 60.3 | element 11 |
| 17 | -53.426 | 1.4 | air |  |
| 18 | -111.123 | 3 | 1.62041 / 60.3 | element 12 |
| 19 | -101.482 | 26.7 | air |  |
| 20 | -66 | 2.3 | 1.7481 / 52.3 | element 13 |
| 21 | -297.14 | 2.3 | air |  |
| 22 | 60.554 | 2.5 | 1.54739 / 53.6 | element 14 |
| 23 | 52.5 | 5.8 | air |  |
| 24 | 59.507 | 6 | 1.54814 / 45.9 | element 15 |
| 25 | -115.4 | 1.5 | air |  |
| 26 | -94.139 | 2 | 1.54739 / 53.6 | element 16 |
| 27 | 262.2 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 6 in text.md |
| magnification_3 | magnification | position 3 | -1.0 |  | 0.004 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.