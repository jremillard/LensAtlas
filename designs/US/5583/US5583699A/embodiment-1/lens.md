# Zoom lens, 11 elements, 1 to 11.41 mm, f/1.85 to 1.93

- lens: US5583699A/embodiment-1
- source: US5583699A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.41
- f_number: 1.85 to 1.93
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 1 to 11.41 mm at f/1.85 to 1.93, with a
half field of 33.15 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.15 | 0.21 | 6.73 | 1.94 | 1.02 | 0.8748294 |
| 2 | 1.81 | not given | not given | 2.44 | 4.49 | 1.58 | 1.38 | 0.8734666 |
| 3 | 11.41 | 1.93 | 3.3 | 6.42 | 0.52 | 1.37 | 1.59 | 0.873984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.28 | 0.3061 | 1.84666 / 23.8 | element 1 |
| 2 | 7.4755 | 2.1409 | 1.51633 / 64.2 | element 2 |
| 3 | -198.4315 | 0.0408 | air |  |
| 4 | 6.6504 | 1.2589 | 1.6968 / 55.5 | element 3 |
| 5 | 16.3819 | d5 | air |  |
| 6 | 12.817 | 0.1633 | 1.7725 / 49.6 | element 4 |
| 7 | 1.8119 | 1.0857 | air |  |
| 8 | -6.6579 | 0.1429 | 1.6968 / 55.5 | element 5 |
| 9 | 2.6709 | 0.25 | air |  |
| 10 | 2.9732 | 0.671 | 1.84666 / 23.8 | element 6 |
| 11 | 10.4334 | d11 | air |  |
| 12 | infinity | 0.3673 | air | stop |
| 13 | 5.0973 | 0.6077 | 1.6968 / 55.5 | element 7 |
| 14 | -6.6462 | 0.1442 | air |  |
| 15 | -3.01 | 0.2041 | 1.68893 / 31.1 | element 8 |
| 16 | -4.061 | d16 | air |  |
| 17 | 6.2677 | 0.1633 | 1.78472 / 25.7 | element 9 |
| 18 | 2.1426 | 0.5836 | 1.51633 / 64.2 | element 10 |
| 19 | -10.4932 | 0.0306 | air |  |
| 20 | 3.6185 | 0.4724 | 1.51633 / 64.2 | element 11 |
| 21 | -14.8477 | d21 | air |  |
| 22 | infinity | 1.0204 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.81 | mm | 0.00724 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 11.41 | mm | 0.0456 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
