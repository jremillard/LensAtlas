# Zoom projection lens, 7 elements, 80 to 120 mm, f/7

- lens: US5278698A/embodiment-16
- source: US5278698A
- example: Embodiment 16, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 7 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/7. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 80 | 7 | not given | 87.348 | 150.080397 |
| 2 | 120 | 7 | not given | 43.788 | 193.424524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -769.547 | 3 | 1.51633 / 64.1 | element 1 |
| 2 | 94.593 | 19.315 | air |  |
| 3 | -102.692 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | 57.844 | 2.726 | air |  |
| 5 | 68.52 | 6 | 1.62004 / 36.3 | element 3 |
| 6 | -849.863 | d6 | air |  |
| 7 | 132.636 | 5 | 1.51633 / 64.1 | element 4 |
| 8 | -126.784 | 0 | air |  |
| 9 | 48.194 | 4.984 | 1.62004 / 36.3 | element 5 |
| 10 | 294.138 | 8.112 | air |  |
| 11 | -348.511 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 47.498 | 31.731 | air |  |
| 13 | 268.987 | 6.6 | 1.51633 / 64.1 | element 7 |
| 14 | -76.324 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 150.08 | mm | 0.6 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
