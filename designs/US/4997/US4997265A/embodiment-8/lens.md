# Zoom lens, 6 elements, 169.94 to 190 mm, f/6 to 6.5

- lens: US4997265A/embodiment-8
- source: US4997265A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 169.94 to 190
- f_number: 6 to 6.5
- half_field_deg: 16.4 to 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying apparatus".
It has 6 elements with spherical surfaces only. The focal length is 169.94 to 190 mm at f/6 to 6.5,
with a half field of 16.4 to 21.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 169.94 | 6 | 16.4 | 3.1 | 8.569 | 9.819 | 1.85 | 150.482769 |
| 2 | 190 | 6.5 | 21.3 | 0.5 | 11.17 | 11.17 | 0.5 | 167.119467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.952 | 3.225 | 1.72342 / 38 | element 1 |
| 2 | -439.204 | d2 | air |  |
| 3 | 260.95 | 11.534 | 1.743 / 49.2 | element 2 |
| 4 | -62.276 | d4 | air |  |
| 5 | -42.449 | 8.072 | 1.71736 / 29.5 | element 3 |
| 6 | -53.387 | 0.5 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 53.387 | 8.072 | 1.71736 / 29.5 | element 4 |
| 9 | 42.449 | d9 | air |  |
| 10 | 62.276 | 11.534 | 1.7433 / 49.2 | element 5 |
| 11 | -260.95 | d11 | air |  |
| 12 | 439.204 | 3.225 | 1.72342 / 38 | element 6 |
| 13 | 58.952 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169.94 | mm | 0.68 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 190 | mm | 0.76 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
