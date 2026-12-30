# Zoom lens, 10 elements, 0.95 to 1.35 mm, f/5.26 to 5.31

- lens: US9019621B2/lens-table-1
- source: US9019621B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 0.95 to 1.35
- f_number: 5.26 to 5.31
- half_field_deg: 71.2 to 33.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Objective optical system and observation
apparatus provided with the same". It has 10 elements with spherical surfaces only. The focal length
is 0.95 to 1.35 mm at f/5.26 to 5.31, with a half field of 71.2 to 33.95 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.015 behind surface 12, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 0.95 | 5.26 | 71.205 | 0.5 | 0.35 | 1.63 | -0.079534 |
| 2 | 1.14 | not given | 48.94 | 0.5 | 1.04 | 0.93 | -0.314601 |
| 3 | 1.31 | not given | 35.59 | 0.5 | 1.81 | 0.16 | -0.733402 |
| 4 | 1.35 | 5.31 | 33.95 | 0.35 | 1.96 | 0.16 | -0.821837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.883 / 40.76 | element 1 |
| 2 | 0.996 | 0.82 | air |  |
| 3 | infinity | 0.31 | 1.514 / 75 |  |
| 4 | infinity | 0.37 | air |  |
| 5 | -6.212 | 0.6 | 1.51742 / 52.43 | element 2 |
| 6 | 7.399 | 0.24 | air |  |
| 7 | 20.66 | 1.09 | 1.51633 / 64.14 | element 3 |
| 8 | -1.988 | d8 | air |  |
| 9 | 5.439 | 0.9 | 1.7725 / 49.6 | element 4 |
| 10 | -3.566 | 0.31 | 1.92286 / 18.9 | element 5 |
| 11 | -8.344 | d11 | air |  |
| 12 | 12 | 0.03 | air |  |
| 13 | infinity | 0.28 | 1.48749 / 70.23 | element 6 |
| 14 | 1.2 | 0.32 | 1.5927 / 35.31 | element 7 |
| 15 | 1.542 | d15 | air |  |
| 16 | 2.648 | 1.45 | 1.48749 / 70.23 | element 8 |
| 17 | -11.997 | 0.16 | air |  |
| 18 | 2.523 | 1.47 | 1.48749 / 70.23 | element 9 |
| 19 | -1.897 | 0.4 | 1.92286 / 18.9 | element 10 |
| 20 | -4.42 | 0.15 | air |  |
| 21 | infinity | 0.4 | 1.523 / 58.5 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 1.6 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.95 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 1.14 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 1.31 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |
| f_4 | focal length | position 4 | 1.35 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.133). The
  patent means something else, or the number was misread.
