# Zoom lens, 13 elements, 39 to 90.003 mm, f/4.04 to 7.15

- lens: US5530593A/embodiment-4
- source: US5530593A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 90.003
- f_number: 4.04 to 7.15
- half_field_deg: 28.63 to 13.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 39 to 90.003 mm at f/4.04 to 7.15, with a half field of 28.63 to
13.16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 39.0003 | 4.04 | 28.63 | 2.9999 | 4.477 | 13.5729 | 6.885295 |
| 2 | 60.001 | not given | not given | 8.8761 | 4.6135 | 7.5602 | 21.576072 |
| 3 | 90.0031 | 7.15 | 13.16 | 16.5386 | 1.498 | 3.0131 | 40.733691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -283.994 | 1.5 | 1.84042 / 43.3 | element 1 |
| 2 | 28.414 | 1.4 | air |  |
| 3 | 31.513 | 5.8 | 1.49782 / 82.6 | element 2 |
| 4 | -123.349 | 0.1 | air |  |
| 5 | 33.106 | 5.5 | 1.59319 / 67.9 | element 3 |
| 6 | -84.046 | d6 | air |  |
| 7 | -31.488 | 1.2 | 1.80411 / 46.5 | element 4 |
| 8 | 17.072 | 3 | 1.74077 / 27.6 | element 5 |
| 9 | -62.389 | 1.4 | air |  |
| 10 | -64.722 | 1.5 | 1.49782 / 82.6 | element 6 |
| 11 | -23.955 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -13.794 | 5.7 | 1.49782 / 82.6 | element 7 |
| 14 | -9.913 | 1.4 | 1.84666 / 23.8 | element 8 |
| 15 | -16.252 | 0.1 | air |  |
| 16 | -46.718 | 2 | 1.48749 / 70.4 | element 9 |
| 17 | -17.605 | 0.1 | air |  |
| 18 | 58.479 | 1.7 | 1.48749 / 70.4 | element 10 |
| 19 | -51.884 | d19 | air |  |
| 20 | -27.261 | 3 | 1.80518 / 25.4 | element 11 |
| 21 | -20.085 | 4.2 | air |  |
| 22 | -19.025 | 1.3 | 1.64 / 60 | element 12 |
| 23 | -517.081 | 6 | air |  |
| 24 | -18.714 | 1.4 | 1.64 / 60 | element 13 |
| 25 | -43.972 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0003 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.001 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 90.0031 | mm | 0.36 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
