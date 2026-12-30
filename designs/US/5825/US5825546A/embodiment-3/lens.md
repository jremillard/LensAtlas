# Telephoto lens, 14 elements, 180 mm, f/4

- lens: US5825546A/embodiment-3
- source: US5825546A
- example: Embodiment 3, in text.md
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
| 1 | infinity | 180 | 4 | 6.85 | 5.8414 | 4.7927 | 41.4987 | 46.314981 |
| 2 | 432.4466 | not given | not given | not given | 12.9846 | 16.6981 | 29.5933 | 46.315997 |
| 3 | 244.6013 | not given | not given | not given | 5.8383 | 34.9466 | 11.3448 | 46.317701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.243 | 2.3 | 1.80384 / 33.9 | element 1 |
| 2 | 80.554 | 6.4 | 1.49782 / 82.6 | element 2 |
| 3 | -184.652 | 0.3 | air |  |
| 4 | 66.099 | 5.5 | 1.49782 / 82.6 | element 3 |
| 5 | 328.393 | d5 | air |  |
| 6 | 73.287 | 2.3 | 1.79631 / 40.9 | element 4 |
| 7 | 36.623 | 8.1 | 1.60311 / 60.7 | element 5 |
| 8 | 565.583 | d8 | air |  |
| 9 | 165.231 | 1.8 | 1.6228 / 57 | element 6 |
| 10 | 28.834 | 4.6 | 1.80384 / 33.9 | element 7 |
| 11 | 57 | 3.45 | air |  |
| 12 | -97.406 | 3.7 | 1.80518 / 25.4 | element 8 |
| 13 | -56.037 | 1.8 | 1.62041 / 60.3 | element 9 |
| 14 | 45.132 | d14 | air |  |
| 15 | 681.031 | 1.8 | 1.72825 / 28.3 | element 10 |
| 16 | 74 | 4.7 | 1.62041 / 60.3 | element 11 |
| 17 | -54.67 | 43.04 | air |  |
| 18 | -63.9 | 2.3 | 1.74443 / 49.5 | element 12 |
| 19 | 2095.159 | 0.3 | air |  |
| 20 | 86 | 6.5 | 1.54814 / 45.9 | element 13 |
| 21 | -49.964 | 2 | air |  |
| 22 | -50.049 | 2.3 | 1.744 / 45.1 | element 14 |
| 23 | -128.959 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 3 in text.md |
| magnification_3 | magnification | position 3 | -1.0 |  | 0.004 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.