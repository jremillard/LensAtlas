# Zoom lens, 13 elements, 56.7 to 289.3 mm, f/4.16 to 5.88

- lens: US7471462B2/embodiment-3
- source: US7471462B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.7 to 289.3
- f_number: 4.16 to 5.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements with spherical surfaces only. The focal length is 56.7 to 289.3 mm at
f/4.16 to 5.88. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 56.7 | 4.16 | not given | 3.68849 | 38.32357 | 11.10247 | 49.368434 |
| 2 | not given | not given | not given | 33.26701 | 19.12045 | 10.67706 | 69.034043 |
| 3 | 289.3 | 5.88 | not given | 46.4363 | 1.20703 | 12.88161 | 84.78785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.99097 | 5.66338 | 1.48749 / 70.23 | element 1 |
| 2 | -920.706 | 0.15 | air |  |
| 3 | 75.88704 | 2.6 | 1.834 / 37.16 | element 2 |
| 4 | 41.6649 | 7.70231 | 1.497 / 81.54 | element 3 |
| 5 | 566.634 | d5 | air |  |
| 6 | -363.861 | 1.4 | 1.713 / 53.87 | element 4 |
| 7 | 18.37204 | 3.97396 | 1.80518 / 25.42 | element 5 |
| 8 | 45.97589 | 2.84206 | air |  |
| 9 | -44.2167 | 1.1 | 1.804 / 46.57 | element 6 |
| 10 | 251.943 | d10 | air |  |
| 11 | 146.9739 | 2.74541 | 1.63854 / 55.38 | element 7 |
| 12 | -65.8563 | 0.15 | air |  |
| 13 | 29.49638 | 4.38952 | 1.497 / 81.54 | element 8 |
| 14 | -341.682 | 1.66962 | air |  |
| 15 | infinity | 0.49722 | air | stop |
| 16 | 23.57055 | 3.4819 | 1.48749 / 70.23 | element 9 |
| 17 | 51.57009 | 1.212 | air |  |
| 18 | 2696.722 | 4.11863 | 1.84666 / 23.78 | element 10 |
| 19 | 31.79237 | d19 | air |  |
| 20 | 44.80326 | 2.07965 | 1.83481 / 42.72 | element 11 |
| 21 | 14.03633 | 1.74153 | 1.64769 / 33.79 | element 12 |
| 22 | 22.37989 | 7.89662 | air |  |
| 23 | 32.23191 | 2.58522 | 1.6398 / 34.46 | element 13 |
| 24 | 1657.931 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.7 | mm | 0.227 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 289.3 | mm | 1.16 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal lengths printed above the spaces, 56.9, 131.2 and 241.2, belong to another example.
- The patent prints no focal length for position 2.
