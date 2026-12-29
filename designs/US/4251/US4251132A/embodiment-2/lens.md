# Zoom lens, 9 elements, 41 to 68 mm

- lens: US4251132A/embodiment-2
- source: US4251132A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41 to 68
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact standard zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 41 to 68 mm, with a half field of
28 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 41 | not given | 28 | 30.46 | 37.162983 |
| 2 | 68 | not given | not given | 3.17 | 51.220572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.573 | 4.1 | 1.4645 / 66 | element 1 |
| 2 | -88.8 | 0.68 | air |  |
| 3 | -123 | 1.3 | 1.883 / 40.8 | element 2 |
| 4 | 27.832 | 4.27 | air |  |
| 5 | 33.881 | 3.88 | 1.84666 / 23.9 | element 3 |
| 6 | 92.741 | d6 | air |  |
| 7 | 56.517 | 2.71 | 1.6968 / 56.5 | element 4 |
| 8 | -445.92 | 0.1 | air |  |
| 9 | 19.465 | 3.95 | 1.64 / 60.1 | element 5 |
| 10 | 54.49 | 0.1 | air |  |
| 11 | 19.896 | 1.81 | 1.618 / 63.4 | element 6 |
| 12 | 24.75 | 3.41 | air |  |
| 13 | 45.992 | 1.2 | 1.84666 / 23.9 | element 7 |
| 14 | 12 | 1.57 | air |  |
| 15 | 13.703 | 4.8 | 1.48749 / 70.1 | element 8 |
| 16 | 16.331 | 2.65 | air |  |
| 17 | 37.468 | 1.75 | 1.84666 / 23.9 | element 9 |
| 18 | 178.352 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field and aperture: the text gives a full angle of about 56 degrees at the wide end and F-numbers
  of 2.8 to 3.5 for the lenses of this invention, not for this table alone.
