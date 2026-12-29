# Zoom lens, 12 elements, 1 to 11.41 mm, f/1.85 to 1.89

- lens: US5583699A/embodiment-4
- source: US5583699A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.41
- f_number: 1.85 to 1.89
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 1 to 11.41 mm at f/1.85 to 1.89, with a
half field of 33.15 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.15 | 0.22 | 5.52 | 2.12 | 1.02 | 0.8700549 |
| 2 | 3.1 | not given | not given | 3.28 | 2.47 | 1.43 | 1.72 | 0.8635204 |
| 3 | 11.41 | 1.89 | 3.3 | 5.31 | 0.44 | 1.83 | 1.31 | 0.8645955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.113 | 0.3061 | 1.84666 / 23.8 | element 1 |
| 2 | 7.736 | 1.1641 | 1.51633 / 64.2 | element 2 |
| 3 | 83.1025 | 0.0408 | air |  |
| 4 | 17.3968 | 0.63 | 1.72 / 50.3 | element 3 |
| 5 | -212.2231 | 0.0408 | air |  |
| 6 | 5.6836 | 0.8489 | 1.72 / 50.3 | element 4 |
| 7 | 16.7357 | d7 | air |  |
| 8 | 13.5151 | 0.1633 | 1.7725 / 49.6 | element 5 |
| 9 | 1.4751 | 0.7513 | air |  |
| 10 | -4.0496 | 0.1429 | 1.6968 / 55.5 | element 6 |
| 11 | 3.0691 | 0.2044 | air |  |
| 12 | 3.0462 | 0.4043 | 1.84666 / 23.8 | element 7 |
| 13 | 21.078 | d13 | air |  |
| 14 | infinity | 0.2449 | air | stop |
| 15 | 4.6349 | 0.5607 | 1.66672 / 48.3 | element 8 |
| 16 | -4.6349 | 0.0851 | air |  |
| 17 | -2.9879 | 0.2041 | 1.68893 / 31.1 | element 9 |
| 18 | -5.1198 | d18 | air |  |
| 19 | 4.2375 | 0.1633 | 1.84666 / 23.8 | element 10 |
| 20 | 1.9591 | 0.5711 | 1.51633 / 64.2 | element 11 |
| 21 | -10.7492 | 0.0306 | air |  |
| 22 | 3.8768 | 0.4255 | 1.48749 / 70.2 | element 12 |
| 23 | -14.1764 | d23 | air |  |
| 24 | infinity | 1.0204 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 11.41 | mm | 0.0456 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
