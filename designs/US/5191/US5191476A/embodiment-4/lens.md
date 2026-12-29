# Zoom lens, 14 elements, 35.998 to 102 mm

- lens: US5191476A/embodiment-4
- source: US5191476A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.998 to 102
- f_number: not given
- half_field_deg: 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements with spherical surfaces only. The focal length is 35.998 to 102 mm, with a half field of
2.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9976 | not given | 2.22 | 3.1834 | 17.2968 | 19.5385 | 39.439872 |
| 2 | 59.9994 | not given | not given | 14.9955 | 9.2013 | 17.1105 | 48.891131 |
| 3 | 102.0004 | not given | not given | 26.3132 | 1.7712 | 17.1911 | 55.213425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.455 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 50.684 | 10.4 | 1.5168 / 64.1 | element 2 |
| 3 | 274.933 | 0.1 | air |  |
| 4 | 48.154 | 8.6 | 1.62041 / 60.1 | element 3 |
| 5 | 236.584 | d5 | air |  |
| 6 | -373.729 | 2 | 1.6968 / 55.6 | element 4 |
| 7 | 18.407 | 6.5 | air |  |
| 8 | -60.903 | 3 | 1.6727 / 32.2 | element 5 |
| 9 | -32.675 | 2.3 | air |  |
| 10 | -22.15 | 1.5 | 1.79668 / 45.4 | element 6 |
| 11 | 218.114 | 0.1 | air |  |
| 12 | 63.247 | 6 | 1.69911 / 27.8 | element 7 |
| 13 | -23.317 | 1 | air |  |
| 14 | -22.268 | 1.5 | 1.84042 / 43.3 | element 8 |
| 15 | -62.995 | d15 | air |  |
| 16 | 83.773 | 4.5 | 1.5168 / 64.1 | element 9 |
| 17 | -78.375 | 0.2 | air |  |
| 18 | 40.598 | 11 | 1.51823 / 58.9 | element 10 |
| 19 | -29.038 | 2 | 1.86074 / 23 | element 11 |
| 20 | -106.992 | d20 | air |  |
| 21 | 65.783 | 5 | 1.79631 / 40.9 | element 12 |
| 22 | -79.123 | 0.1 | air |  |
| 23 | 65.913 | 4 | 1.51823 / 58.9 | element 13 |
| 24 | -71.555 | 3.5 | air |  |
| 25 | -38.601 | 2 | 1.90265 / 35.7 | element 14 |
| 26 | 90.587 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9976 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.4377 | mm | 0.158 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 59.9994 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.8877 | mm | 0.196 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102.0004 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.2087 | mm | 0.221 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
