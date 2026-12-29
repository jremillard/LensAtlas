# Zoom lens, 11 elements, 36.2 to 110 mm, f/2.8 to 7.1

- lens: US5078481A/embodiment-2
- source: US5078481A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 110
- f_number: 2.8 to 7.1
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.2 to 110 mm at f/2.8 to 7.1, with a
half field of 30.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 30.85 | 18.34 | 9.84 | 1.14 | 9.100333 |
| 2 | 67.4 | not given | not given | 7.74 | 3.17 | 26.1 | 9.076146 |
| 3 | 110 | 7.1 | not given | 0.99 | 0.5 | 56.2 | 9.082737 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.01 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 27.71 | 3.09 | air |  |
| 3 | 33.47 | 4.01 | 1.72825 / 28.5 | element 2 |
| 4 | 398.82 | d4 | air |  |
| 5 | 48.22 | 2.86 | 1.51633 / 64.1 | element 3 |
| 6 | -80.36 | 0.2 | air |  |
| 7 | 31.99 | 5.56 | 1.57135 / 53 | element 4 |
| 8 | -24.9 | 2.62 | 1.84666 / 23.9 | element 5 |
| 9 | 439.82 | 3 | air |  |
| 10 | infinity | 3.18 | air | stop |
| 11 | 59.98 | 3.03 | 1.834 / 37.2 | element 6 |
| 12 | 27.72 | 0.68 | air |  |
| 13 | 52.79 | 2.91 | 1.69895 / 30.1 | element 7 |
| 14 | -42.04 | d14 | air |  |
| 15 | 133.61 | 3.5 | 1.58144 / 40.8 | element 8 |
| 16 | -38.23 | 5.74 | air |  |
| 17 | -23.5 | 1.2 | 1.834 / 37.2 | element 9 |
| 18 | -2030.23 | 1.32 | air |  |
| 19 | -57.26 | 1.5 | 1.62299 / 58.1 | element 10 |
| 20 | 70.66 | d20 | air |  |
| 21 | 74.63 | 2.79 | 1.60311 / 60.7 | element 11 |
| 22 | 212.84 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 67.4 | mm | 0.27 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 110 | mm | 0.44 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
