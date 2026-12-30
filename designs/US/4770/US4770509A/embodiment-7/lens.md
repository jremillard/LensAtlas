# Zoom lens, 8 elements, 36 to 68.8 mm

- lens: US4770509A/embodiment-7
- source: US4770509A
- example: Embodiment 7, in text.md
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
| 1 | 36 | 3.55 | not given | 32.449 | 44.069065 |
| 2 | 51.6 | 3.55 | not given | 12.293 | 54.467346 |
| 3 | 68.8 | 3.55 | not given | 0.666 | 65.929842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.184 | 2.2 | 1.78797 / 47.53 | element 1 |
| 2 | 22.261 | 8.6 | air |  |
| 3 | -149.671 | 1.4 | 1.79631 / 40.98 | element 2 |
| 4 | 47.868 | 2.12 | air |  |
| 5 | 38.994 | 4.5 | 1.79504 / 28.57 | element 3 |
| 6 | 769.489 | d6 | air |  |
| 7 | 39.513 | 3.2 | 1.78797 / 47.53 | element 4 |
| 8 | 1084.914 | 0 | air |  |
| 9 | 24.621 | 7.047 | 1.6516 / 58.54 | element 5 |
| 10 | 900 | 1.5 | 1.86074 / 23 | element 6 |
| 11 | 65.977 | 3.798 | air |  |
| 12 | -122.759 | 2.59 | 1.80458 / 25.49 | element 7 |
| 13 | 19.809 | 2.969 | air |  |
| 14 | 50.558 | 3.2 | 1.6727 / 32.16 | element 8 |
| 15 | -36.663 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 68.8 | mm | 0.275 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent prints one F-number, 3.55, for the whole zoom range.
