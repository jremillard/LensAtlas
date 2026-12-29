# Zoom lens, 7 elements, 1 to 2 mm, f/3.26 to 5

- lens: US6813091B2/embodiment-4
- source: US6813091B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 3.26 to 5
- half_field_deg: 29.2 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and photographing apparatus
having the same". It has 7 elements with spherical surfaces only. The focal length is 1 to 2 mm at
f/3.26 to 5, with a half field of 29.2 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.26 | 29.2 | 1.44 | 0.37 | 0.57 | 0.127982 |
| 2 | 1.38 | not given | not given | 0.91 | 1.1 | 0.37 | 0.130547 |
| 3 | 2 | 5 | 15.6 | 0.33 | 1.87 | 0.18 | 0.132251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.064 | 0.1 | 1.603112 / 60.6 | element 1 |
| 2 | 1.126 | 0.31 | air |  |
| 3 | 11.174 | 0.08 | 1.48749 / 70.2 | element 2 |
| 4 | 1.088 | 0.19 | air |  |
| 5 | 1.042 | 0.21 | 1.834 / 37.2 | element 3 |
| 6 | 1.502 | d6 | air |  |
| 7 | infinity | 0.12 | air | stop |
| 8 | 1.03 | 0.64 | 1.882997 / 40.8 | element 4 |
| 9 | -2.658 | 0.08 | air |  |
| 10 | -0.921 | 0.15 | 1.84666 / 23.9 | element 5 |
| 11 | 1.216 | 0.11 | air |  |
| 12 | -10.234 | 0.19 | 1.834807 / 42.7 | element 6 |
| 13 | -0.994 | d13 | air |  |
| 14 | 8.57 | 0.26 | 1.696797 / 55.5 | element 7 |
| 15 | -2.016 | d15 | air |  |
| 16 | infinity | 0.37 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1.38 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
