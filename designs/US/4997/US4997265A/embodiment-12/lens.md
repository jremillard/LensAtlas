# Zoom lens, 6 elements, 154.08 to 177.18 mm, f/5.5 to 6

- lens: US4997265A/embodiment-12
- source: US4997265A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 154.08 to 177.18
- f_number: 5.5 to 6
- half_field_deg: 14.3 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying apparatus".
It has 6 elements with spherical surfaces only. The focal length is 154.08 to 177.18 mm at f/5.5 to
6, with a half field of 14.3 to 15.6 degrees. The table gives 2 positions.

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
| 1 | 154.08 | 5.5 | 14.3 | 9.221 | 4.579 | 7.93 | 5.87 | 136.728122 |
| 2 | 177.18 | 6 | 15.6 | 4.684 | 9.116 | 10.606 | 3.194 | 155.310934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.34 | 3 | 1.56732 / 42.8 | element 1 |
| 2 | -1857.9 | d2 | air |  |
| 3 | 197.474 | 10.55 | 1.72 / 50.3 | element 2 |
| 4 | -71.494 | d4 | air |  |
| 5 | -49.16 | 9.48 | 1.76182 / 26.6 | element 3 |
| 6 | -65.435 | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 65.435 | 9.48 | 1.76182 / 26.6 | element 4 |
| 9 | 49.16 | d9 | air |  |
| 10 | 71.494 | 10.55 | 1.72 / 50.3 | element 5 |
| 11 | -197.474 | d11 | air |  |
| 12 | 1857.9 | 3 | 1.56732 / 42.8 | element 6 |
| 13 | 62.34 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 154.08 | mm | 0.616 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 177.18 | mm | 0.709 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
