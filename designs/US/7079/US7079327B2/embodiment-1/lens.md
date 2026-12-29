# Zoom lens, 15 elements, 12.81 to 762.07 mm

- lens: US7079327B2/embodiment-1
- source: US7079327B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.81 to 762.07
- f_number: not given
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Large zoom ratio zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 12.81 to 762.07 mm, with a half field of 5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 12.81 | not given | 5 | 5.97 | 205.76 | 2.32 |
| 2 | 128.08 | not given | not given | 112.5 | 75.21 | 26.33 |
| 3 | 762.07 | not given | not given | 137.5 | 9.68 | 66.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 336.007 | 3 | 1.58144 / 40.7 | element 1 |
| 2 | 97.913 | 17.39 | 1.497 / 81.5 | element 2 |
| 3 | -627.188 | 0.1 | air |  |
| 4 | 114.694 | 11.18 | 1.497 / 81.5 | element 3 |
| 5 | 742.008 | d5 | air |  |
| 6 | -82.527 | 1.74 | 1.834 / 37.1 | element 4 |
| 7 | 63.127 | 7.31 | air |  |
| 8 | -55.64 | 10.88 | 1.8466 / 23.9 | element 5 |
| 9 | -18.609 | 1.5 | 1.74399 / 44.8 | element 6 |
| 10 | 125.082 | d10 | air |  |
| 11 | 163.213 | 5.23 | 1.755 / 52.3 | element 7 |
| 12 | -105.762 | 0.1 | air |  |
| 13 | 47.955 | 1.5 | 1.8466 / 23.9 | element 8 |
| 14 | 31.09 | 8.83 | 1.497 / 81.5 | element 9 |
| 15 | -783.299 | d15 | air |  |
| 16 | infinity | 4 | air | stop |
| 17 | -32.866 | 1.2 | 1.6727 / 32.1 | element 10 |
| 18 | -91.57 | 2.55 | 1.8466 / 23.9 | element 11 |
| 19 | -48.902 | 3.55 | air |  |
| 20 | 37.379 | 2 | 1.8348 / 42.7 | element 12 |
| 21 | 51.526 | 9.53 | air |  |
| 22 | 53.021 | 3.45 | 1.497 / 81.5 | element 13 |
| 23 | -49.97 | 0.1 | air |  |
| 24 | 57.335 | 1 | 1.8348 / 42.7 | element 14 |
| 25 | 10.626 | 3.53 | 1.62004 / 36.2 | element 15 |
| 26 | 19.815 | 2 | air |  |
| 27 | infinity | 4 | 1.51633 / 64 |  |
| 28 | infinity | 41.64 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.81 | mm | 0.0512 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 128.08 | mm | 0.512 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 762.07 | mm | 3.05 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
