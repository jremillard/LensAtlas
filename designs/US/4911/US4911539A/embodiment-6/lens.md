# Zoom lens, 9 elements, 36 to 78.799 mm

- lens: US4911539A/embodiment-6
- source: US4911539A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78.799
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36 to 78.799 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.1005 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 35.9999 | not given | not given | 11.0915 | 8.823414 |
| 2 | 55.0046 | not given | not given | 5.1475 | 27.024452 |
| 3 | 78.7992 | not given | not given | 1.7475 | 49.815132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.896 | 3.3 | 1.77279 / 49.4 | element 1 |
| 2 | 38.542 | 2.2 | air |  |
| 3 | -23.833 | 1.5 | 1.79631 / 40.9 | element 2 |
| 4 | 10.814 | 5 | 1.62374 / 47.1 | element 3 |
| 5 | -82.253 | 0.6 | air |  |
| 6 | 36.707 | 4 | 1.66755 / 42 | element 4 |
| 7 | -10.006 | 2 | 1.79504 / 28.6 | element 5 |
| 8 | -19.117 | 2.201 | air |  |
| 9 | -286.558 | 1.2 | 1.67025 / 57.6 | element 6 |
| 10 | -46.221 | d10 | air |  |
| 11 | -41.753 | 3 | 1.79504 / 28.6 | element 7 |
| 12 | -16.267 | 0.8 | air |  |
| 13 | -20.906 | 1.2 | 1.834 / 37.3 | element 8 |
| 14 | -79.583 | 3.5 | air |  |
| 15 | -12.24 | 1.3 | 1.834 / 37.3 | element 9 |
| 16 | -34.254 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9999 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.823 | mm | 0.0353 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55.0046 | mm | 0.22 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.021 | mm | 0.108 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 78.7992 | mm | 0.315 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.807 | mm | 0.199 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
