# Zoom lens, 16 elements, 29 to 101.37 mm, f/4.54 to 5.75

- lens: US6462885B2/embodiment-1
- source: US6462885B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.37
- f_number: 4.54 to 5.75
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 16 elements with spherical surfaces only. The focal length is 29 to 101.37 mm at
f/4.54 to 5.75, with a half field of 36.75 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.54 | 36.75 | 1.89 | 12.99 | 11.52 | 40.453688 |
| 2 | 54.74 | not given | not given | 10.94 | 6.28 | 8.24 | 56.076705 |
| 3 | 101.37 | 5.75 | 12.05 | 22.39 | 1.45 | 7.12 | 59.296355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.687 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 42.162 | 8.7 | 1.603112 / 60.6 | element 2 |
| 3 | 467.815 | 0.15 | air |  |
| 4 | 36.727 | 6.4 | 1.733997 / 51.5 | element 3 |
| 5 | 125.386 | d5 | air |  |
| 6 | 64.747 | 1.2 | 1.834807 / 42.7 | element 4 |
| 7 | 11.848 | 5.34 | air |  |
| 8 | -38.336 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 29.098 | 0.2 | air |  |
| 10 | 21.706 | 3.1 | 1.84666 / 23.9 | element 6 |
| 11 | -41.601 | 0.6 | air |  |
| 12 | -22.294 | 1 | 1.804 / 46.6 | element 7 |
| 13 | -120.841 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 37.07 | 0.9 | 1.805181 / 25.4 | element 8 |
| 16 | 24.498 | 3 | 1.6393 / 44.9 | element 9 |
| 17 | -39.035 | 0.2 | air |  |
| 18 | 40.272 | 3.3 | 1.570989 / 50.8 | element 10 |
| 19 | -15.064 | 0.9 | 1.84666 / 23.9 | element 11 |
| 20 | -36.396 | 1.73 | air |  |
| 21 | -40.584 | 2 | 1.84666 / 23.9 | element 12 |
| 22 | -13.785 | 0.9 | 1.749497 / 35.3 | element 13 |
| 23 | 83.142 | d23 | air |  |
| 24 | -132.327 | 3.8 | 1.48749 / 70.2 | element 14 |
| 25 | -22.027 | 0.2 | air |  |
| 26 | 110.113 | 4 | 1.48749 / 70.2 | element 15 |
| 27 | -41.738 | 2.38 | air |  |
| 28 | -19.597 | 1.4 | 1.84666 / 23.9 | element 16 |
| 29 | -33.679 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 54.74 | mm | 0.219 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.37 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
