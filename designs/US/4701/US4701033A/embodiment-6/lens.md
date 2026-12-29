# Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4

- lens: US4701033A/embodiment-6
- source: US4701033A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.5 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 10 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.5 to 4. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.5 | not given | 2 | 6.807 | 12.776 | 11.504674 |
| 2 | 62 | 4 | not given | 16.192 | 2.84 | 3.028 | 25.218981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.765 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 32.919 | 3.3 | 1.6968 / 56.47 | element 2 |
| 3 | 81.801 | 0.15 | air |  |
| 4 | 21.854 | 3.7 | 1.6968 / 56.47 | element 3 |
| 5 | 41.983 | d5 | air |  |
| 6 | -56.377 | 1.1 | 1.6968 / 56.47 | element 4 |
| 7 | 23.449 | 1.7 | 1.84666 / 23.83 | element 5 |
| 8 | 61.159 | d8 | air |  |
| 9 | -739.579 | 2.137 | 1.7725 / 49.77 | element 6 |
| 10 | -44.632 | 0.15 | air |  |
| 11 | 20.429 | 1.75 | 1.7725 / 49.77 | element 7 |
| 12 | -168.967 | 0.55 | air |  |
| 13 | -25.806 | 0.8 | 1.75 / 25.14 | element 8 |
| 14 | 25.777 | 3.176 | air |  |
| 15 | 413.929 | 2.94 | 1.8075 / 35.45 | element 9 |
| 16 | -21.059 | d16 | air |  |
| 17 | -28.941 | 1.8 | 1.7725 / 49.77 | element 10 |
| 18 | 806.731 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 62 | mm | 0.248 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 8. The distance is not printed.
