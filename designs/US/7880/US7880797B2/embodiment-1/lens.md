# Camera lens, 12 elements, 60.07 mm, f/4.08

- lens: US7880797B2/embodiment-1
- source: US7880797B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.07
- f_number: 4.08
- half_field_deg: 13.35
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -0.5

## Description

A camera lens by Sony Corporation from the patent "Tilt lens system and image pickup apparatus". It
has 12 elements with spherical surfaces only. The focal length is 60.07 mm at f/4.08, with a half
field of 13.35 degrees. The table gives 3 positions.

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
| 1 | 60.07 | 4.08 | 13.35 | infinity | 0 | 1 |
| 2 | not given | not given | not given | 594.8 | -0.1 | 3.453 |
| 3 | not given | not given | not given | 117.5 | -0.5 | 13.198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.511 | 1.419 | 1.8042 / 46.5 | element 1 |
| 2 | 22.989 | 18.881 | air |  |
| 3 | 37.877 | 5 | 1.83481 / 42.7 | element 2 |
| 4 | -102.795 | 15.545 | air |  |
| 5 | infinity | 4.836 | air | stop |
| 6 | -24.951 | 1.29 | 1.84666 / 23.8 | element 3 |
| 7 | 32.005 | 8.397 | 1.51742 / 52.2 | element 4 |
| 8 | -25.195 | 0.2 | air |  |
| 9 | 87.854 | 3.02 | 1.90366 / 31.3 | element 5 |
| 10 | -67.646 | d10 | air |  |
| 11 | 32.16 | 3.769 | 1.84666 / 23.8 | element 6 |
| 12 | -85.718 | 0.9 | 1.80518 / 25.5 | element 7 |
| 13 | 24.613 | 5 | air |  |
| 14 | 80 | 1.216 | 1.83481 / 42.7 | element 8 |
| 15 | 23.022 | 4.685 | 1.58144 / 40.9 | element 9 |
| 16 | -59.586 | 2.415 | air |  |
| 17 | -120.001 | 1.2 | 1.7725 / 49.6 | element 10 |
| 18 | 120.001 | 2.047 | air |  |
| 19 | -37.102 | 1.2 | 1.7725 / 49.6 | element 11 |
| 20 | 272.653 | 0.5 | air |  |
| 21 | 70.026 | 3.5 | 1.62041 / 60.3 | element 12 |
| 22 | -70.026 | 44.578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.07 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| m_2 | magnification | position 2 | -0.1 |  | 0.0008 | printed | lens table of Embodiment 1 in text.md |
| m_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is a tilt lens. This file has it with all groups on one axis.
- Image height: the patent prints a maximum of 14.2.
- F-number and field are printed for infinity only.
