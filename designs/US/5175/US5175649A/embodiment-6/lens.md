# Zoom lens, 5 elements, 10 to 16 mm, f/5 to 5.6

- lens: US5175649A/embodiment-6
- source: US5175649A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16
- f_number: 5 to 5.6
- half_field_deg: 11.5 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements with
spherical surfaces only. The focal length is 10 to 16 mm at f/5 to 5.6, with a half field of 11.5 to
7.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 10 | 5 | 11.5 | 13.616 | 3.996 | 1.14993 |
| 2 | not given | not given | not given | 7.075 | 5.835 | 1.138663 |
| 3 | 16 | 5.6 | 7.5 | 2.987 | 7.674 | 1.124575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.2395 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 19.1004 | d2 | air |  |
| 3 | 15.5237 | 1.6 | 1.79952 / 42.24 | element 2, stop |
| 4 | -27.6412 | 0.2 | air |  |
| 5 | 6.0233 | 1.9912 | 1.57309 / 42.57 | element 3 |
| 6 | -25.2015 | 3.0292 | 1.80518 / 25.43 | element 4 |
| 7 | 4.1977 | 4.7622 | air |  |
| 8 | 13.9759 | 2.7 | 1.48749 / 70.2 | element 5 |
| 9 | -9.5957 | d9 | air |  |
| 10 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d2 = 7.075, d9 = 5.835 mm.
- Stop: the patent marks this surface as the pupil.
- The patent prints no focal length for position 2.
