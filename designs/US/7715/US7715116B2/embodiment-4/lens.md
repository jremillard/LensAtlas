# Telephoto lens, 8 elements, 291 mm, f/4.12

- lens: US7715116B2/embodiment-4
- source: US7715116B2
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 291
- f_number: 4.12
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.25

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 291 mm at f/4.12, with a half field of 4.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 6.908 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 291 | 4.12 | 4.2 | infinity | 0 | 11.49 | 73.59 | 54.954781 |
| 2 | not given | not given | not given | 14556 | -0.02 | 12.51 | 72.57 | 54.954903 |
| 3 | not given | not given | not given | 1165 | -0.25 | 25.3 | 59.78 | 54.943554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.788 | 8.21 | 1.48749 / 70.2 | element 1 |
| 2 | -1820.141 | 0.5 | air |  |
| 3 | 74.742 | 12 | 1.43875 / 95 | element 2 |
| 4 | 3555.257 | 2.65 | air |  |
| 5 | infinity | 3.5 | 1.8044 / 39.6 | element 3 |
| 6 | 220.063 | 42.42 | air |  |
| 7 | 56.85 | 2.5 | 1.744 / 44.8 | element 4 |
| 8 | 32.121 | 10 | 1.497 / 81.6 | element 5 |
| 9 | 505.628 | d9 | air |  |
| 10 | -427.554 | 6 | 1.80518 / 25.4 | element 6 |
| 11 | -72.989 | 2.2 | 1.57135 / 53 | element 7 |
| 12 | 36.096 | d12 | air |  |
| 13 | -78.673 | 5.21 | 1.60562 / 43.7 | element 8 |
| 14 | -54.918 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 291 | mm | 1.16 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
