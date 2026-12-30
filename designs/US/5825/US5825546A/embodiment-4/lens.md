# Telephoto lens, 14 elements, 180 mm, f/4

- lens: US5825546A/embodiment-4
- source: US5825546A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 14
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
length and vibration compensation". It has 14 elements with spherical surfaces only. The focal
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

| position | object distance | focal length | F-number | half field (deg) | d5 | d8 | d14 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 180 | 4 | 6.85 | 6.0881 | 4.9909 | 41.2953 | 57.701977 |
| 2 | 432.1614 | not given | not given | not given | 13.1805 | 16.8115 | 29.4747 | 57.702070 |
| 3 | 244.7331 | not given | not given | not given | 6.6987 | 34.9074 | 10.7682 | 57.702023 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.015 | 2.3 | 1.80384 / 33.9 | element 1 |
| 2 | 80.2 | 6.4 | 1.49782 / 82.6 | element 2 |
| 3 | -210.359 | 0.3 | air |  |
| 4 | 68.3 | 5.5 | 1.49782 / 82.6 | element 3 |
| 5 | 696.519 | d5 | air |  |
| 6 | 73.297 | 2.3 | 1.79631 / 40.9 | element 4 |
| 7 | 36.623 | 8.1 | 1.60311 / 60.7 | element 5 |
| 8 | 487.935 | d8 | air |  |
| 9 | 204.17 | 1.8 | 1.61272 / 58.6 | element 6 |
| 10 | 28.834 | 4.6 | 1.80384 / 33.9 | element 7 |
| 11 | 56.72 | 3.4 | air |  |
| 12 | -99.8 | 3.7 | 1.80518 / 25.4 | element 8 |
| 13 | -56.846 | 1.8 | 1.62041 / 60.3 | element 9 |
| 14 | 46.587 | d14 | air |  |
| 15 | -2925.357 | 1.8 | 1.72825 / 28.3 | element 10 |
| 16 | 77 | 5.5 | 1.6228 / 57 | element 11 |
| 17 | -55.283 | 27.8 | air |  |
| 18 | -141.646 | 4 | 1.78472 / 25.8 | element 12 |
| 19 | -96.153 | 12.1 | air |  |
| 20 | -63.926 | 2.5 | 1.80454 / 39.6 | element 13 |
| 21 | 267.372 | 0.85 | air |  |
| 22 | 109.199 | 5 | 1.76684 / 46.8 | element 14 |
| 23 | -165.108 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -1.0 |  | 0.004 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.