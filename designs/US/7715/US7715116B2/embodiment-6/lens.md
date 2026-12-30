# Telephoto lens, 8 elements, 292.2 mm, f/4.1

- lens: US7715116B2/embodiment-6
- source: US7715116B2
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 292.2
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.25

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 292.2 mm at f/4.1, with a half field of 4.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 3.5 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 292.2 | 4.1 | 4.2 | infinity | 0 | 7.5 | 56.45 | 54.935916 |
| 2 | not given | not given | not given | 14612 | -0.02 | 8.36 | 55.59 | 54.935906 |
| 3 | not given | not given | not given | 1172 | -0.25 | 18.75 | 45.2 | 54.907012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.256 | 8.28 | 1.48749 / 70.2 | element 1 |
| 2 | 7306.498 | 0.5 | air |  |
| 3 | 89.289 | 12.15 | 1.43875 / 95 | element 2 |
| 4 | -340.63 | 2.29 | air |  |
| 5 | -369.528 | 5 | 1.79952 / 42.2 | element 3 |
| 6 | 345.506 | 59.22 | air |  |
| 7 | 44.144 | 2.3 | 1.79952 / 42.2 | element 4 |
| 8 | 28.6 | 8.72 | 1.497 / 81.6 | element 5 |
| 9 | 769.111 | d9 | air |  |
| 10 | 208.986 | 5.92 | 1.80518 / 25.4 | element 6 |
| 11 | -71.396 | 2 | 1.744 / 44.8 | element 7 |
| 12 | 31.785 | d12 | air |  |
| 13 | -42.448 | 3.5 | 1.68893 / 31.1 | element 8 |
| 14 | -37.013 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.2 | mm | 1.17 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
