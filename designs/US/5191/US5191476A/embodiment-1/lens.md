# Zoom lens, 14 elements, 36 to 102 mm

- lens: US5191476A/embodiment-1
- source: US5191476A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: not given
- half_field_deg: 0
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements with spherical surfaces only. The focal length is 36 to 102 mm, with a half field of 0
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | not given | 0.00275 | 3.4087 | 20.1182 | 13.2124 | 44.962006 |
| 2 | 59.9999 | not given | not given | 18.5718 | 13.6283 | 7.0392 | 53.727721 |
| 3 | 102.0002 | not given | not given | 31.7962 | 7.5055 | 3.8684 | 59.966818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.768 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 73.483 | 12.4 | 1.5186 / 70 | element 2 |
| 3 | -280.849 | 0.1 | air |  |
| 4 | 45.375 | 9 | 1.56384 / 60.7 | element 3 |
| 5 | 124.562 | d5 | air |  |
| 6 | 418.949 | 2 | 1.7481 / 52.3 | element 4 |
| 7 | 18.477 | 5.55 | air |  |
| 8 | -51.766 | 2 | 1.84042 / 43.4 | element 5 |
| 9 | 76.133 | 0.35 | air |  |
| 10 | 33.856 | 9 | 1.73038 / 25.5 | element 6 |
| 11 | -15.704 | 1.7 | 1.90265 / 35.7 | element 7 |
| 12 | -443.341 | d12 | air |  |
| 13 | 126.681 | 4 | 1.4645 / 65.8 | element 8 |
| 14 | -97.873 | 0.2 | air |  |
| 15 | 46.279 | 11 | 1.51823 / 58.9 | element 9 |
| 16 | -26.974 | 2 | 1.86074 / 23 | element 10 |
| 17 | -70.75 | d17 | air |  |
| 18 | 59.247 | 6.5 | 1.79631 / 40.9 | element 11 |
| 19 | -76.39 | 0.15 | air |  |
| 20 | 30.786 | 3.9 | 1.56883 / 56 | element 12 |
| 21 | 66.406 | 3.35 | air |  |
| 22 | -102.3 | 1.85 | 1.80384 / 33.9 | element 13 |
| 23 | 29.128 | 4.3 | air |  |
| 24 | -124.935 | 3.6 | 1.51823 / 58.9 | element 14 |
| 25 | -45.97 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.9643 | mm | 0.18 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 59.9999 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.7309 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.0002 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.971 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
