# Zoom lens, 10 elements, 36.041 to 78.007 mm, f/3.6 to 7.8

- lens: US4911539A/embodiment-15
- source: US4911539A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.041 to 78.007
- f_number: 3.6 to 7.8
- half_field_deg: 30.4 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.041 to 78.007 mm at f/3.6 to 7.8, with a half field
of 30.4 to 15.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 36.0406 | 3.6 | 30.4 | 10.2962 | 10.05674 |
| 2 | 53.9643 | not given | not given | 4.8262 | 27.94389 |
| 3 | 78.0068 | 7.8 | 15.55 | 1.4362 | 51.94231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.301 | 2.95 | 1.53172 / 49.1 | element 1 |
| 2 | 60.911 | 1.3 | air |  |
| 3 | -29.322 | 1.5 | 1.80411 / 46.4 | element 2 |
| 4 | 52.671 | 1.6 | air |  |
| 5 | -15.256 | 2 | 1.62588 / 35.6 | element 3 |
| 6 | -22.604 | 0.2 | air |  |
| 7 | 66.896 | 3 | 1.7495 / 35.2 | element 4 |
| 8 | -34.55 | 0.2 | air |  |
| 9 | 40.919 | 4 | 1.51823 / 59 | element 5 |
| 10 | -10.351 | 1 | 1.86074 / 23 | element 6 |
| 11 | -17.63 | 2.49 | air |  |
| 12 | -81.747 | 1.2 | 1.7552 / 27.6 | element 7 |
| 13 | -43.25 | d13 | air |  |
| 14 | -37.663 | 2.7 | 1.80458 / 25.5 | element 8 |
| 15 | -14.682 | 1.66 | air |  |
| 16 | -12.526 | 1.2 | 1.834 / 37.3 | element 9 |
| 17 | -49.501 | 2.1 | air |  |
| 18 | -17.095 | 1.3 | 1.834 / 37.3 | element 10 |
| 19 | -41.16 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0406 | mm | 0.144 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 53.9643 | mm | 0.216 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 78.0068 | mm | 0.312 | printed | lens table of Embodiment 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.0536 | mm | 0.0402 | printed | lens table of Embodiment 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.9353 | mm | 0.112 | printed | lens table of Embodiment 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.9215 | mm | 0.208 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
