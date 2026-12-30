# Camera lens, 14 elements, 59.83 mm, f/4.08

- lens: US7880797B2/embodiment-3
- source: US7880797B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 59.83
- f_number: 4.08
- half_field_deg: 13.45
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.5

## Description

A camera lens by Sony Corporation from the patent "Tilt lens system and image pickup apparatus". It
has 14 elements with spherical surfaces only. The focal length is 59.83 mm at f/4.08, with a half
field of 13.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d10 |
|---|---|---|---|---|---|---|
| 1 | 59.83 | 4.08 | 13.45 | infinity | 0 | 1.7 |
| 2 | not given | not given | not given | 603.2 | -0.1 | 7.512 |
| 3 | not given | not given | not given | 125.0 | -0.5 | 30.764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -427.297 | 1.419 | 1.83481 / 42.7 | element 1 |
| 2 | 29.73 | 12.098 | air |  |
| 3 | 49.823 | 3.829 | 1.834 / 37.3 | element 2 |
| 4 | -76.827 | 19.998 | air |  |
| 5 | infinity | 9 | air | stop |
| 6 | -25.84 | 1.29 | 1.84666 / 23.8 | element 3 |
| 7 | 63.853 | 11 | 1.48749 / 70.4 | element 4 |
| 8 | -29.534 | 0.2 | air |  |
| 9 | 378.417 | 3.492 | 1.90366 / 31.3 | element 5 |
| 10 | -50.4 | d10 | air |  |
| 11 | 28.217 | 4.053 | 1.90366 / 31.3 | element 6 |
| 12 | -895.027 | 0.9 | 1.78472 / 25.7 | element 7 |
| 13 | 25.475 | 5.3 | air |  |
| 14 | 84.906 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 21.867 | 7.5 | 1.62004 / 36.3 | element 9 |
| 16 | -37.274 | 1 | 1.72342 / 38 | element 10 |
| 17 | -80.621 | 0.2 | air |  |
| 18 | 56.873 | 3.741 | 1.69895 / 30 | element 11 |
| 19 | -49.738 | 1.2 | 1.883 / 40.8 | element 12 |
| 20 | 57.058 | 1.688 | air |  |
| 21 | -104.803 | 1.2 | 1.90366 / 31.3 | element 13 |
| 22 | 104.803 | 0.302 | air |  |
| 23 | 46.876 | 3.215 | 1.497 / 81.6 | element 14 |
| 24 | 288.8 | 47.811 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 59.83 | mm | 0.239 | printed | lens table of Embodiment 3 in text.md |
| m_2 | magnification | position 2 | -0.1 |  | 0.0008 | printed | lens table of Embodiment 3 in text.md |
| m_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is a tilt lens. This file has it with all groups on one axis.
- Image height: the patent prints a maximum of 14.2.
- F-number and field are printed for infinity only.
