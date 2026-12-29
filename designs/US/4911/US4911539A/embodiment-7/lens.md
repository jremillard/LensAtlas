# Zoom lens, 9 elements, 36 to 78.799 mm

- lens: US4911539A/embodiment-7
- source: US4911539A
- example: Embodiment 7, in text.md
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
- Stop: 0.7445 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 35.9999 | not given | not given | 10.8394 | 9.240276 |
| 2 | 55.0045 | not given | not given | 4.8954 | 27.438775 |
| 3 | 78.7991 | not given | not given | 1.4954 | 50.223858 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.736 | 3.3 | 1.77279 / 49.4 | element 1 |
| 2 | 54.611 | 2 | air |  |
| 3 | -26.717 | 4 | 1.79631 / 40.9 | element 2 |
| 4 | 108.044 | 8 | 1.62374 / 47.1 | element 3 |
| 5 | -111.993 | 0.1 | air |  |
| 6 | 36.746 | 4 | 1.66755 / 42 | element 4 |
| 7 | -9.551 | 2 | 1.79504 / 28.6 | element 5 |
| 8 | -24.926 | 1.489 | air |  |
| 9 | -286.558 | 1.2 | 1.67003 / 47.1 | element 6 |
| 10 | -46.478 | d10 | air |  |
| 11 | -40.38 | 3 | 1.79504 / 28.6 | element 7 |
| 12 | -15.986 | 0.8 | air |  |
| 13 | -18.789 | 1.2 | 1.834 / 37.3 | element 8 |
| 14 | -44.492 | 3.5 | air |  |
| 15 | -12.981 | 1.3 | 1.834 / 37.3 | element 9 |
| 16 | -51.24 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9999 | mm | 0.144 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 55.0045 | mm | 0.22 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.439 | mm | 0.11 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78.7991 | mm | 0.315 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.225 | mm | 0.201 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
