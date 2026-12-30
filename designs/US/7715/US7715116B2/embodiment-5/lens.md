# Telephoto lens, 8 elements, 291.01 mm, f/4.1

- lens: US7715116B2/embodiment-5
- source: US7715116B2
- example: Embodiment 5, in text.md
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
- magnification: 0 to -0.26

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
- Stop: 4 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 291.01 | 4.1 | 4.2 | infinity | 0 | 8 | 56.67 | 80.862368 |
| 2 | not given | not given | not given | 14598 | -0.02 | 9.06 | 55.61 | 80.862564 |
| 3 | not given | not given | not given | 1165 | -0.26 | 22.49 | 42.18 | 80.864489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.912 | 8.09 | 1.48749 / 70.2 | element 1 |
| 2 | -1504.536 | 0.5 | air |  |
| 3 | 73.414 | 12 | 1.43875 / 95 | element 2 |
| 4 | 1674.109 | 2.73 | air |  |
| 5 | 5346.467 | 3.5 | 1.8044 / 39.6 | element 3 |
| 6 | 240.885 | 39.64 | air |  |
| 7 | 59.222 | 2.5 | 1.74999 / 43.8 | element 4 |
| 8 | 32.298 | 9.31 | 1.497 / 81.6 | element 5 |
| 9 | 434.058 | d9 | air |  |
| 10 | -905.46 | 5.71 | 1.80518 / 25.4 | element 6 |
| 11 | -104.036 | 2.2 | 1.57517 / 54.6 | element 7 |
| 12 | 40.921 | d12 | air |  |
| 13 | -52.885 | 3.5 | 1.76867 / 26.7 | element 8 |
| 14 | -47.477 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 291.01 | mm | 1.16 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distances of positions 2 and 3: calculated here so that the image stays on the film. The
  printed magnifications then follow, which confirms the spaces.
