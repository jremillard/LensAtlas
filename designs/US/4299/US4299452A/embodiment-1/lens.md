# Zoom lens, 8 elements, 100 to 190.3 mm, f/4

- lens: US4299452A/embodiment-1
- source: US4299452A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.3
- f_number: 4
- half_field_deg: 31 to 17.525
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having two movable lens groups". It
has 8 elements with spherical surfaces only. The focal length is 100 to 190.3 mm at f/4, with a half
field of 31 to 17.525 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 84.69 | 121.745913 |
| 2 | not given | 4 | not given | 26.12 | 155.587389 |
| 3 | 190.3 | 4 | 17.525 | 1.32 | 182.853545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.799 | 5 | 1.65844 / 50.9 | element 1 |
| 2 | 58.7639 | 20.95 | air |  |
| 3 | -2567.561 | 3.61 | 1.65844 / 50.9 | element 2 |
| 4 | 109.0964 | 12.06 | air |  |
| 5 | 90.9147 | 9.36 | 1.7552 / 27.5 | element 3 |
| 6 | 185.0424 | d6 | air |  |
| 7 | 107.2556 | 8.17 | 1.60311 / 60.7 | element 4 |
| 8 | -1095.825 | 0.42 | air |  |
| 9 | 66.0308 | 8.51 | 1.60311 / 60.7 | element 5 |
| 10 | 180.8917 | 3.335 | air |  |
| 11 | infinity | 3.335 | air | stop |
| 12 | 83.1661 | 12.61 | 1.60311 / 60.7 | element 6 |
| 13 | 139.4522 | 2.68 | air |  |
| 14 | -463.8195 | 5.12 | 1.80518 / 25.4 | element 7 |
| 15 | 50.2922 | 13.26 | air |  |
| 16 | 219.199 | 8.83 | 1.63636 / 35.4 | element 8 |
| 17 | -100.9856 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 190.3 | mm | 0.761 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between R10 and R11, without a distance. The middle of the space is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
