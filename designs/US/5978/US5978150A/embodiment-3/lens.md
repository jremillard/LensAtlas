# Zoom lens, 18 elements, 14.9 to 80.6 mm, f/2 to 3.5

- lens: US5978150A/embodiment-3
- source: US5978150A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 14.9 to 80.6
- f_number: 2 to 3.5
- half_field_deg: 20.25 to 3.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 14.9 to 80.6 mm at f/2 to 3.5, with a half field of 20.25 to 3.94
degrees. The table gives 6 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.9 | 2 | 20.25 | 0.433 | 46.886 | 1.025 | 7.021 | 37.140046 |
| 2 | not given | not given | not given | 3.79 | 41.511 | 3.588 | 6.476 | 36.96628 |
| 3 | not given | not given | not given | 9.062 | 31.854 | 10.024 | 4.424 | 36.200051 |
| 4 | not given | not given | not given | 13.681 | 22.718 | 15.348 | 3.618 | 34.565006 |
| 5 | not given | not given | not given | 15.915 | 16.937 | 20.107 | 2.405 | 32.264255 |
| 6 | 80.6 | 3.5 | 3.94 | 17.29 | 13.015 | 24.089 | 0.971 | 29.377726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 60.982 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 31.5 | 7 | 1.6172 / 54 | element 2 |
| 5 | 180.089 | 0.2 | air |  |
| 6 | 34.3 | 5 | 1.62374 / 47.1 | element 3 |
| 7 | 125.694 | d7 | air |  |
| 8 | 64.415 | 1.2 | 1.74443 / 49.5 | element 4 |
| 9 | 18.566 | 5 | air |  |
| 10 | -438.679 | 1.1 | 1.744 / 45 | element 5 |
| 11 | 39.902 | 0.2 | air |  |
| 12 | 24.467 | 4.8 | 1.7552 / 27.6 | element 6 |
| 13 | -130 | 1 | 1.74443 / 49.5 | element 7 |
| 14 | 24.445 | d14 | air |  |
| 15 | 59.53 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -30 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -54.316 | 0.2 | air |  |
| 18 | 32.103 | 2.8 | 1.49782 / 82.5 | element 10 |
| 19 | -148.716 | d19 | air |  |
| 20 | 240.167 | 2.37 | 1.80518 / 25.3 | element 11 |
| 21 | -19.136 | 1 | 1.59319 / 67.9 | element 12 |
| 22 | 25.161 | 3.1 | air |  |
| 23 | -13.945 | 1 | 1.59319 / 67.9 | element 13 |
| 24 | -308.112 | d24 | air |  |
| 25 | -42 | 2 | 1.7481 / 52.3 | element 14 |
| 26 | -28.744 | 0.2 | air |  |
| 27 | -78.699 | 1 | 1.80518 / 25.3 | element 15 |
| 28 | 28.563 | 4.7 | 1.49782 / 82.5 | element 16 |
| 29 | -29.514 | 0.2 | air |  |
| 30 | 73.513 | 3.1 | 1.49782 / 82.5 | element 17 |
| 31 | -56.022 | 0.2 | air |  |
| 32 | 43.932 | 4.6 | 1.49782 / 82.5 | element 18 |
| 33 | -41.052 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 3 in text.md |
| f_6 | focal length | position 6 | 80.6 | mm | 0.322 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2 and 3 and 4 and 5.
