# Zoom lens, 7 elements, 38.7 to 103.1 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-2
- source: US5398135A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103.1
- f_number: 4.6 to 9.2
- half_field_deg: 28.9 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 38.7 to 103.1 mm at f/4.6 to 9.2, with a half field of 28.9 to
11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 38.7 | 4.6 | 28.9 | 14.11 | 7.988675 |
| 2 | 63 | not given | not given | 7.74 | 29.592103 |
| 3 | 103.1 | 9.2 | 11.9 | 3.8 | 65.107599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.491 | 2.64 | 1.55089 / 44.45 | element 1 |
| 2 | 95.384 | 1.22 | air |  |
| 3 | -25.306 | 5.76 | 1.86733 / 41.78 | element 2 |
| 4 | 12.958 | 0.1 | air |  |
| 5 | 13.477 | 8.28 | 1.64035 / 54.81 | element 3 |
| 6 | -29.786 | 0.1 | air |  |
| 7 | 31.309 | 3.34 | 1.48749 / 70.21 | element 4 |
| 8 | -21.862 | d8 | air |  |
| 9 | -43.703 | 2.71 | 1.57798 / 42.99 | element 5 |
| 10 | -16.81 | 2.6 | air |  |
| 11 | -16.149 | 1.5 | 1.755 / 52.3 | element 6 |
| 12 | -170.793 | 3.49 | air |  |
| 13 | -13.365 | 1.5 | 1.48749 / 70.21 | element 7 |
| 14 | -35.351 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 103.1 | mm | 0.412 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
