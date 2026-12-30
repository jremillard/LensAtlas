# Telephoto lens, 8 elements, 291.01 mm, f/4.1

- lens: US7715116B2/embodiment-1
- source: US7715116B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 291.01
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.25

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 291.01 mm at f/4.1, with a half field of 4.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: 6.722 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 291.01 | 4.1 | 4.2 | infinity | 0 | 11.28 | 74.74 | 53.918978 |
| 2 | not given | not given | not given | 14530 | -0.02 | 12.3 | 73.72 | 53.919008 |
| 3 | not given | not given | not given | 1165 | -0.25 | 25.07 | 60.95 | 53.909388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.225 | 8.31 | 1.48749 / 70.2 | element 1 |
| 2 | -1623.208 | 0.5 | air |  |
| 3 | 74.138 | 12 | 1.43875 / 95 | element 2 |
| 4 | 2644.674 | 2.71 | air |  |
| 5 | infinity | 3.5 | 1.80651 / 43.2 | element 3 |
| 6 | 220.986 | 42.49 | air |  |
| 7 | 56.983 | 2.5 | 1.74851 / 43.8 | element 4 |
| 8 | 31.982 | 9.24 | 1.497 / 81.6 | element 5 |
| 9 | 515.563 | d9 | air |  |
| 10 | -428.107 | 5.98 | 1.82952 / 24.4 | element 6 |
| 11 | -75.095 | 2.57 | 1.578 / 47.8 | element 7 |
| 12 | 35.98 | d12 | air |  |
| 13 | -80.226 | 5.39 | 1.62586 / 35.8 | element 8 |
| 14 | -55.206 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 291.01 | mm | 1.16 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
