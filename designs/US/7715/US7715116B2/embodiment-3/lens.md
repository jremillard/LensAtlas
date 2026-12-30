# Telephoto lens, 8 elements, 290.98 mm, f/4.1

- lens: US7715116B2/embodiment-3
- source: US7715116B2
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 290.98
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.25

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 290.98 mm at f/4.1, with a half field of 4.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 10.17 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 290.98 | 4.1 | 4.2 | infinity | 0 | 14.17 | 71.16 | 53.971437 |
| 2 | not given | not given | not given | 14547 | -0.02 | 15.22 | 70.11 | 53.971295 |
| 3 | not given | not given | not given | 1164 | -0.25 | 28.3 | 57.03 | 54.000012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.014 | 8.09 | 1.48749 / 70.2 | element 1 |
| 2 | -1026.964 | 0.5 | air |  |
| 3 | 79.162 | 10.55 | 1.43875 / 95 | element 2 |
| 4 | 948.739 | 9.15 | air |  |
| 5 | infinity | 3.5 | 1.804 / 39.5 | element 3 |
| 6 | 186.305 | 42.15 | air |  |
| 7 | 55.547 | 2.87 | 1.74399 / 45.8 | element 4 |
| 8 | 32.594 | 9.23 | 1.497 / 81.6 | element 5 |
| 9 | 1795.98 | d9 | air |  |
| 10 | -299.442 | 4.13 | 1.84666 / 23.8 | element 6 |
| 11 | -69.493 | 2.2 | 1.5714 / 45.7 | element 7 |
| 12 | 35.265 | d12 | air |  |
| 13 | -80.988 | 3.5 | 1.65 / 33.4 | element 8 |
| 14 | -54.934 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 290.98 | mm | 1.16 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
