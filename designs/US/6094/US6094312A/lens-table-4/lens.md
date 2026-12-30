# Zoom lens, 15 elements, 1 to 19.7 mm, f/1.65 to 2.84

- lens: US6094312A/lens-table-4
- source: US6094312A
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.7
- f_number: 1.65 to 2.84
- half_field_deg: 31.05 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.7 mm at f/1.65 to 2.84, with a half field
of 31.05 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.05 | 0.22 | 7.28 | 0.5 | 2.68 | 1.461094 |
| 2 | 7.66 | not given | not given | 5.4 | 2.11 | 2.22 | 0.96 | 1.438651 |
| 3 | 19.7 | 2.84 | 1.75 | 6.86 | 0.65 | 1.12 | 2.06 | 1.432849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.257 | 0.3 | 1.846659 / 23.8 | element 1 |
| 2 | 7.634 | 0.36 | air |  |
| 3 | 10.87 | 0.99 | 1.603112 / 60.7 | element 2 |
| 4 | -84.464 | 0.05 | air |  |
| 5 | 6.156 | 1.33 | 1.603112 / 60.7 | element 3 |
| 6 | 95.517 | d6 | air |  |
| 7 | 22.162 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.597 | 0.5 | air |  |
| 9 | -4.863 | 0.15 | 1.834 / 37.2 | element 5 |
| 10 | 4.907 | 0.27 | air |  |
| 11 | 3.799 | 0.62 | 1.846659 / 23.8 | element 6 |
| 12 | -4.675 | 0.03 | air |  |
| 13 | -3.804 | 0.17 | 1.785896 / 44.2 | element 7 |
| 14 | 217.759 | d14 | air |  |
| 15 | infinity | 0.42 | air | stop |
| 16 | 53.443 | 0.85 | 1.583126 / 59.4 | element 8 |
| 17 | -4.258 | 0.05 | air |  |
| 18 | 5.595 | 1.05 | 1.719995 / 50.3 | element 9 |
| 19 | -2.961 | 0.25 | 1.846659 / 23.8 | element 10 |
| 20 | -12.916 | d20 | air |  |
| 21 | -4.385 | 0.17 | 1.603112 / 60.7 | element 11 |
| 22 | 1.992 | 0.49 | 1.846659 / 23.8 | element 12 |
| 23 | 3.225 | d23 | air |  |
| 24 | 9.664 | 0.75 | 1.583126 / 59.4 | element 13 |
| 25 | -4.531 | 0.05 | air |  |
| 26 | 3.53 | 0.17 | 1.846659 / 23.8 | element 14 |
| 27 | 1.79 | 0.03 | air |  |
| 28 | 1.812 | 1.06 | 1.51633 / 64.2 | element 15 |
| 29 | -18.764 | 0.49 | air |  |
| 30 | infinity | 1.07 | 1.51633 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 7.66 | mm | 0.0306 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 19.7 | mm | 0.0788 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the radius of surface 11 is 3.799; the patent prints 3.779. US5847882A
  prints the same lens with 3.799. Only then do the printed focal lengths 7.66 and 19.7 come out
  (7.660 and 19.72 instead of 7.672 and 19.77).
