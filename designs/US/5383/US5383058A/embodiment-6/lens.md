# Zoom lens, 9 elements, 200 to 400 mm

- lens: US5383058A/embodiment-6
- source: US5383058A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200 to 400
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 200 to 400 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | not given | not given | 44.1731 | 31.23069 | 31.01067 | 155.193835 |
| 2 | 300 | not given | not given | 70.90362 | 17.65277 | 100.7891 | 72.262919 |
| 3 | 400 | not given | not given | 74.24344 | 5.58476 | 150.47905 | 31.301249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.5724 | 6 | 1.593189 / 67.87 | element 1 |
| 2 | -60.2393 | 2.5 | 1.749501 / 35.19 | element 2 |
| 3 | -168.7267 | d3 | air |  |
| 4 | -116.6589 | 3.5 | 1.860741 / 23.01 | element 3 |
| 5 | -44.6231 | 1.6 | 1.51823 / 58.9 | element 4 |
| 6 | 200.6085 | 2.4 | air |  |
| 7 | -188.2477 | 1.6 | 1.6968 / 55.6 | element 5 |
| 8 | 50.9322 | d8 | air |  |
| 9 | 150.9884 | 6.5 | 1.620409 / 60.14 | element 6 |
| 10 | -130.073 | 3 | 1.860741 / 23.01 | element 7 |
| 11 | -236.0883 | d11 | air |  |
| 12 | 193.7822 | 8 | 1.593189 / 67.87 | element 8 |
| 13 | -81.7527 | 3 | 1.860741 / 23.01 | element 9 |
| 14 | -124.1565 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 400 | mm | 1.6 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
