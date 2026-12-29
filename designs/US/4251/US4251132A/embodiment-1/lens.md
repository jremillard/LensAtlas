# Zoom lens, 8 elements, 41 to 58.2 mm

- lens: US4251132A/embodiment-1
- source: US4251132A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41 to 58.2
- f_number: not given
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact standard zoom lens". It
has 8 elements with spherical surfaces only. The focal length is 41 to 58.2 mm, with a half field of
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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 41 | not given | 28 | 21.78 | 37.682843 |
| 2 | 58.2 | not given | not given | 1.33 | 46.795197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1430.844 | 3.42 | 1.6825 / 44.7 | element 1 |
| 2 | -78 | 0.18 | air |  |
| 3 | -90.88 | 1.46 | 1.83481 / 42.7 | element 2 |
| 4 | 27.915 | 4.91 | air |  |
| 5 | 33.881 | 3.48 | 1.69895 / 30.1 | element 3 |
| 6 | 107.95 | d6 | air |  |
| 7 | 57.855 | 3.23 | 1.816 / 46.6 | element 4 |
| 8 | -212.5 | 2.11 | air |  |
| 9 | 23.205 | 2.84 | 1.81554 / 44.4 | element 5 |
| 10 | 34.5 | 0.1 | air |  |
| 11 | 19.35 | 3.54 | 1.64 / 60.1 | element 6 |
| 12 | 38.667 | 1.38 | air |  |
| 13 | 60.35 | 1.3 | 1.84666 / 23.9 | element 7 |
| 14 | 14.4 | 8.84 | air |  |
| 15 | -13639.246 | 3.96 | 1.883 / 40.8 | element 8 |
| 16 | -56.177 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 58.2 | mm | 0.233 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field and aperture: the text gives a full angle of about 56 degrees at the wide end and F-numbers
  of 2.8 to 3.5 for the lenses of this invention, not for this table alone.
