# Zoom lens, 7 elements, 68.2 to 36 mm, f/3.6

- lens: US4198128A/embodiment-1
- source: US4198128A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 68.2 to 36
- f_number: 3.6
- half_field_deg: 17.5 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Wide angle zoom lens system". It has
7 elements with spherical surfaces only. The focal length is 68.2 to 36 mm at f/3.6, with a half
field of 17.5 to 31.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 68.2 | 3.6 | 17.5 | 0.62 | 62.767805 |
| 2 | 36 | 3.6 | 31.5 | 32.49 | 42.710722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1813.2 | 3.3 | 1.74 / 28.3 | element 1 |
| 2 | -148.86 | 0.1 | air |  |
| 3 | 1368 | 2 | 1.7352 / 40.9 | element 2 |
| 4 | 22.76 | 7.5 | air |  |
| 5 | 27.62 | 3.2 | 1.8052 / 25.4 | element 3 |
| 6 | 39.89 | d6 | air |  |
| 7 | 39.08 | 3.7 | 1.67 / 57.1 | element 4 |
| 8 | -303.76 | 0.1 | air |  |
| 9 | 22.02 | 4.5 | 1.6779 / 55.4 | element 5 |
| 10 | 221.41 | 4 | air |  |
| 11 | -69.18 | 2 | 1.8052 / 25.4 | element 6 |
| 12 | 18.82 | 4 | air |  |
| 13 | -1328.3 | 3.5 | 1.683 / 31.5 | element 7 |
| 14 | -27.59 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
