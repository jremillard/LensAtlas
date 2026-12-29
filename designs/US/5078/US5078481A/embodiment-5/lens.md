# Zoom lens, 11 elements, 36.19 to 135.05 mm, f/3.6 to 8.1

- lens: US5078481A/embodiment-5
- source: US5078481A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 135.05
- f_number: 3.6 to 8.1
- half_field_deg: 30.85 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.19 to 135.05 mm at f/3.6 to 8.1, with
a half field of 30.85 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.19 | 3.6 | 30.85 | 26.09 | 14.12 | 1 | 6.970821 |
| 2 | 79.25 | not given | not given | 10.08 | 3.38 | 37.14 | 6.875897 |
| 3 | 135.05 | 8.1 | 9.1 | 0.96 | 0.51 | 75.09 | 6.704944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.75 | 1.75 | 1.83481 / 42.7 | element 1 |
| 2 | 26.52 | 2.5 | air |  |
| 3 | 30.55 | 4.7 | 1.74077 / 27.8 | element 2 |
| 4 | 391.32 | d4 | air |  |
| 5 | 38.53 | 3.17 | 1.51633 / 64.1 | element 3 |
| 6 | -85.8 | 0.2 | air |  |
| 7 | 26.78 | 4.73 | 1.58267 / 46.4 | element 4 |
| 8 | -31.69 | 1.71 | 1.84666 / 23.9 | element 5 |
| 9 | 126.19 | 5.74 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 62.28 | 1.08 | 1.834 / 37.2 | element 6 |
| 12 | 21.92 | 1.18 | air |  |
| 13 | 39.71 | 2.95 | 1.68893 / 31.1 | element 7 |
| 14 | -52.35 | d14 | air |  |
| 15 | 82.28 | 3.5 | 1.58144 / 40.8 | element 8 |
| 16 | -35.3 | 0.1 | air |  |
| 17 | 384.26 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 35.12 | 5.96 | air |  |
| 19 | -15.29 | 1.5 | 1.60311 / 60.7 | element 10 |
| 20 | -53.93 | d20 | air |  |
| 21 | -117 | 2 | 1.60311 / 60.7 | element 11 |
| 22 | -192.4 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 79.25 | mm | 0.317 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 135.05 | mm | 0.54 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
