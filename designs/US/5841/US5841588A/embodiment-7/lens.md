# Zoom lens, 15 elements, 72 to 292 mm, f/4.18 to 5.61

- lens: US5841588A/embodiment-7
- source: US5841588A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 292
- f_number: 4.18 to 5.61
- half_field_deg: 16.84 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 15 elements with spherical surfaces only. The focal length is 72 to 292 mm at f/4.18 to 5.61,
with a half field of 16.84 to 4.23 degrees. The table gives 3 positions.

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
| 1 | 72 | 4.18 | 16.84 | 0.72072 | 5.83864 | 50.99489 | 23.65967 | 42.35174 |
| 2 | 150 | not given | not given | 27.24305 | 15.54781 | 20.31159 | 18.11147 | 65.60872 |
| 3 | 292 | 5.61 | 4.23 | 63.99765 | 10.98458 | 3.37677 | 2.85492 | 91.96291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.4811 | 2.2 | 1.8061 / 33.27 | element 1 |
| 2 | 91.9226 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -474.6497 | 0.4 | air |  |
| 4 | 91.3271 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -6333.1535 | d5 | air |  |
| 6 | -189.4134 | 1.7 | 1.796681 / 45.37 | element 4 |
| 7 | 50.6942 | 2 | air |  |
| 8 | 37.021 | 4.6 | 1.648311 / 33.75 | element 5 |
| 9 | 149.1064 | d9 | air |  |
| 10 | -60.0215 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 48.1105 | 1.6 | air |  |
| 12 | 58.3502 | 4.3 | 1.69911 / 27.83 | element 7 |
| 13 | -102.1363 | d13 | air |  |
| 14 | -617.4713 | 2 | 1.79631 / 40.9 | element 8 |
| 15 | 81.9385 | 3.6 | 1.51823 / 58.9 | element 9 |
| 16 | -79.4737 | 0.8 | air |  |
| 17 | 73.5897 | 6 | 1.64 / 60.03 | element 10 |
| 18 | -33.8537 | 1.3 | 1.80384 / 33.89 | element 11 |
| 19 | -101.91 | 0.8 | air |  |
| 20 | 67.3041 | 4.1 | 1.48749 / 70.41 | element 12 |
| 21 | -74.1129 | 2 | 1.60342 / 38.03 | element 13 |
| 22 | -187.3444 | d22 | air |  |
| 23 | 225.6792 | 3 | 1.69911 / 27.83 | element 14 |
| 24 | -66.973 | 3.8 | air |  |
| 25 | -57.7477 | 1.5 | 1.772789 / 49.45 | element 15 |
| 26 | 32.7659 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
