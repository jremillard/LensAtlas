# Zoom lens, 8 elements, 36 to 68.8 mm

- lens: US4770509A/embodiment-6
- source: US4770509A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.8
- f_number: 3.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens comprising two groups of lenses". It
has 8 elements with spherical surfaces only. The focal length is 36 to 68.8 mm at f/3.55. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.55 | not given | 32.39 | 44.049295 |
| 2 | 51.6 | 3.55 | not given | 12.235 | 54.413578 |
| 3 | 68.8 | 3.55 | not given | 0.607 | 65.826282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.707 | 2.2 | 1.79668 / 45.52 | element 1 |
| 2 | 22.266 | 8.6 | air |  |
| 3 | -148.707 | 1.4 | 1.79631 / 40.98 | element 2 |
| 4 | 48.256 | 2.119 | air |  |
| 5 | 38.995 | 4.7 | 1.79504 / 28.57 | element 3 |
| 6 | 673.048 | d6 | air |  |
| 7 | 37.932 | 3.2 | 1.78797 / 47.53 | element 4 |
| 8 | 645.844 | 0.1 | air |  |
| 9 | 26.345 | 7.086 | 1.713 / 53.97 | element 5 |
| 10 | -130 | 1.5 | 1.86074 / 23 | element 6 |
| 11 | 64.526 | 3.807 | air |  |
| 12 | -128.042 | 2.605 | 1.80368 / 33.81 | element 7 |
| 13 | 20.023 | 3.005 | air |  |
| 14 | 50.958 | 3.2 | 1.66755 / 42.01 | element 8 |
| 15 | -35.962 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 68.8 | mm | 0.275 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent prints one F-number, 3.55, for the whole zoom range.
- Misprint: the longest focal length is 68.8 in the line above the table and 68.000 in the table of
  the spaces. The lens gives 68.61, so 68.8 is used.
