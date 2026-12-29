# Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.5

- lens: US5175649A/embodiment-5
- source: US5175649A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 4 to 5.5
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/4 to 5.5, with a half field of 23 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 10 | 4 | 23 | 16.359 | 4.586 | 1.159961 |
| 2 | not given | not given | not given | 7.582 | 7.532 | 1.157812 |
| 3 | 20 | 5.5 | 12 | 1 | 11.951 | 1.152302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.5134 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 9.64 | 3.0363 | air |  |
| 3 | 11.947 | 1.9 | 1.80518 / 28.43 | element 2 |
| 4 | 17.7744 | d4 | air |  |
| 5 | 22.3008 | 1.9 | 1.757 / 47.87 | element 3 |
| 6 | -21.5575 | 0.2 | air |  |
| 7 | 7.6777 | 3.4103 | 1.53172 / 48.9 | element 4, stop |
| 8 | -14.6228 | 3.7264 | 1.78472 / 25.71 | element 5 |
| 9 | 5.7788 | 5.9343 | air |  |
| 10 | 18.1354 | 1.9 | 1.7725 / 49.66 | element 6 |
| 11 | -41.9515 | d11 | air |  |
| 12 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d4 = 7.582, d11 = 7.532 mm.
- Stop: the patent marks this surface as the pupil.
- The patent prints no focal length for position 2.
