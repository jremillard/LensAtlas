# Zoom lens, 7 elements, 38.7 to 103.1 mm, f/4.6 to 9.2

- lens: US5398135A/embodiment-3
- source: US5398135A
- example: Embodiment 3, in text.md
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
| 1 | 38.7 | 4.6 | 28.9 | 14.48 | 7.838288 |
| 2 | 63 | not given | not given | 7.88 | 29.422836 |
| 3 | 103.1 | 9.2 | 11.9 | 3.8 | 64.928334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.359 | 2.7 | 1.53172 / 48.84 | element 1 |
| 2 | 106.176 | 1.18 | air |  |
| 3 | -26.345 | 5.98 | 1.8475 / 43.03 | element 2 |
| 4 | 12.677 | 0.1 | air |  |
| 5 | 13.139 | 8.52 | 1.6223 / 53.11 | element 3 |
| 6 | -31.745 | 0.1 | air |  |
| 7 | 32.337 | 3.28 | 1.497 / 81.61 | element 4 |
| 8 | -22.162 | d8 | air |  |
| 9 | -45.945 | 2.74 | 1.60801 / 46.21 | element 5 |
| 10 | -17.311 | 2.37 | air |  |
| 11 | -17.27 | 1.5 | 1.741 / 52.6 | element 6 |
| 12 | -184.133 | 3.66 | air |  |
| 13 | -13.109 | 1.5 | 1.497 / 81.61 | element 7 |
| 14 | -41.497 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 103.1 | mm | 0.412 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
