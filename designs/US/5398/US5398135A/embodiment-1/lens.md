# Zoom lens, 7 elements, 38.7 to 103.1 mm, f/4.5 to 9

- lens: US5398135A/embodiment-1
- source: US5398135A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7 to 103.1
- f_number: 4.5 to 9
- half_field_deg: 28.8 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 38.7 to 103.1 mm at f/4.5 to 9, with a half field of 28.8 to 11.9
degrees. The table gives 3 positions.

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
| 1 | 38.7 | 4.5 | 28.8 | 15.01 | 7.010189 |
| 2 | 63 | not given | not given | 8.08 | 28.728692 |
| 3 | 103.1 | 9 | 11.9 | 3.8 | 64.451752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.872 | 2.53 | 1.51602 / 56.8 | element 1 |
| 2 | 70.448 | 1.39 | air |  |
| 3 | -23.895 | 8.75 | 1.816 / 46.62 | element 2 |
| 4 | 13.302 | 0.1 | air |  |
| 5 | 13.731 | 5.2 | 1.63854 / 55.38 | element 3 |
| 6 | -29.312 | 0.1 | air |  |
| 7 | 27.115 | 3.6 | 1.456 / 90.31 | element 4 |
| 8 | -22.673 | d8 | air |  |
| 9 | -42.373 | 2.82 | 1.58921 / 41.08 | element 5 |
| 10 | -17.028 | 2.38 | air |  |
| 11 | -17.518 | 1.5 | 1.755 / 52.33 | element 6 |
| 12 | -148.066 | 3.98 | air |  |
| 13 | -13.065 | 1.5 | 1.456 / 90.31 | element 7 |
| 14 | -42.368 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 103.1 | mm | 0.412 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
