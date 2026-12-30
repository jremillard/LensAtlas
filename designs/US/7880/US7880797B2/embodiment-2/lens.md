# Camera lens, 13 elements, 60.05 mm, f/4.08

- lens: US7880797B2/embodiment-2
- source: US7880797B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.05
- f_number: 4.08
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.5

## Description

A camera lens by Sony Corporation from the patent "Tilt lens system and image pickup apparatus". It
has 13 elements with spherical surfaces only. The focal length is 60.05 mm at f/4.08, with a half
field of 13.4 degrees. The table gives 3 positions.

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
| 1 | 60.05 | 4.08 | 13.4 | infinity | 0 | 1.738 |
| 2 | not given | not given | not given | 605.5 | -0.1 | 7.448 |
| 3 | not given | not given | not given | 125.5 | -0.5 | 30.292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -487.139 | 1.419 | 1.83481 / 42.7 | element 1 |
| 2 | 29.473 | 12.83 | air |  |
| 3 | 53.775 | 3.8 | 1.834 / 37.3 | element 2 |
| 4 | -73.478 | 20.04 | air |  |
| 5 | infinity | 9 | air | stop |
| 6 | -28.607 | 1.29 | 1.84666 / 23.8 | element 3 |
| 7 | 64.741 | 11 | 1.48749 / 70.4 | element 4 |
| 8 | -30.535 | 0.2 | air |  |
| 9 | 410.431 | 3.357 | 1.90366 / 31.3 | element 5 |
| 10 | -53.519 | d10 | air |  |
| 11 | 27.456 | 4.073 | 1.90366 / 31.3 | element 6 |
| 12 | infinity | 0.9 | 1.78472 / 25.7 | element 7 |
| 13 | 25 | 5.3 | air |  |
| 14 | 85.165 | 1.2 | 1.883 / 40.8 | element 8 |
| 15 | 21.152 | 7.5 | 1.62004 / 36.3 | element 9 |
| 16 | -98.126 | 1.839 | air |  |
| 17 | 179.755 | 3.537 | 1.71736 / 29.5 | element 10 |
| 18 | -35.462 | 1.2 | 1.883 / 40.8 | element 11 |
| 19 | 165.604 | 1.144 | air |  |
| 20 | -113.231 | 1.2 | 1.90366 / 31.3 | element 12 |
| 21 | 113.231 | 0.324 | air |  |
| 22 | 47.726 | 3.005 | 1.497 / 81.6 | element 13 |
| 23 | 156.071 | 48.156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.05 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| m_2 | magnification | position 2 | -0.1 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |
| m_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is a tilt lens. This file has it with all groups on one axis.
- Image height: the patent prints a maximum of 14.2.
- F-number and field are printed for infinity only.
