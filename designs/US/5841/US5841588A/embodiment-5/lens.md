# Zoom lens, 15 elements, 71.4 to 292 mm, f/4.18 to 5.61

- lens: US5841588A/embodiment-5
- source: US5841588A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 292
- f_number: 4.18 to 5.61
- half_field_deg: 16.83 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 15 elements with spherical surfaces only. The focal length is 71.4 to 292 mm at f/4.18 to
5.61, with a half field of 16.83 to 4.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.18 | 16.83 | 2.8617 | 2.48092 | 51.18721 | 25.43404 | 42.3003 |
| 2 | 150 | not given | not given | 29.88992 | 12.38252 | 20.27195 | 19.41949 | 66.0076 |
| 3 | 292 | 5.61 | 4.23 | 67.94453 | 6.88488 | 5.42781 | 1.70665 | 94.11647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.029 | 2.2 | 1.8061 / 33.27 | element 1 |
| 2 | 90.2555 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -498.1887 | 0.4 | air |  |
| 4 | 89.3973 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -11932.368 | d5 | air |  |
| 6 | -145.6476 | 1.7 | 1.796681 / 45.37 | element 4 |
| 7 | 43.5093 | 2 | air |  |
| 8 | 34.864 | 4.6 | 1.648311 / 33.75 | element 5 |
| 9 | 351.0881 | d9 | air |  |
| 10 | -64.4069 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 49.7607 | 1.6 | air |  |
| 12 | 64.4924 | 4.3 | 1.69911 / 27.83 | element 7 |
| 13 | -109.716 | d13 | air |  |
| 14 | -225.3807 | 2 | 1.79631 / 40.9 | element 8 |
| 15 | 123.3469 | 3.6 | 1.51823 / 58.9 | element 9 |
| 16 | -63.6497 | 0.8 | air |  |
| 17 | 69.2577 | 6.5 | 1.64 / 60.03 | element 10 |
| 18 | -33.739 | 1.3 | 1.80384 / 33.89 | element 11 |
| 19 | -98.7166 | 0.8 | air |  |
| 20 | 85.6308 | 4 | 1.48749 / 70.41 | element 12 |
| 21 | -74.7968 | 2 | 1.60342 / 38.03 | element 13 |
| 22 | -235.8495 | d22 | air |  |
| 23 | 202.1553 | 3 | 1.69911 / 27.83 | element 14 |
| 24 | -73.3733 | 3.8 | air |  |
| 25 | -65.4273 | 1.5 | 1.772789 / 49.45 | element 15 |
| 26 | 34.554 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
