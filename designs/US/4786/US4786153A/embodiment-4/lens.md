# Macro lens, 8 elements, 51.5 mm, f/2.86

- lens: US4786153A/embodiment-4
- source: US4786153A
- example: Embodiment 4, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.86
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A macro lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.86, with a half
field of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 51.5 | 2.86 | 22.75 | 3.6 | 0.727 | 38.49909 |
| 2 | 135.854 | not given | not given | not given | 7.289 | 2.336 | 60.97513 |
| 3 | 81.6126 | not given | 5.17 | not given | 6.69 | 6.107 | 78.91646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.2176 | 2.5 | 1.72 / 50.25 | element 1 |
| 2 | -213.6049 | 0.15 | air |  |
| 3 | 18.286 | 3 | 1.7859 / 44.18 | element 2 |
| 4 | 29.1936 | 0.72 | air |  |
| 5 | 60.8301 | 1.24 | 1.58144 / 40.75 | element 3 |
| 6 | 14.7356 | d6 | air |  |
| 7 | infinity | 3.3 | air | stop |
| 8 | -18.2868 | 2.74 | 1.7618 / 27.11 | element 4 |
| 9 | 278.6021 | 5.3 | 1.7725 / 49.66 | element 5 |
| 10 | -22.8068 | 0.15 | air |  |
| 11 | 43.1647 | 2.9111 | 1.72 / 50.25 | element 6 |
| 12 | -122.2355 | d12 | air |  |
| 13 | -5146.8708 | 1.4 | 1.51633 / 64.15 | element 7 |
| 14 | 30.3529 | 2.08 | air |  |
| 15 | -398.4014 | 2.41 | 1.58144 / 40.75 | element 8 |
| 16 | -53.695 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 5.17 at magnification -1 is the one that the light at the image has.
- Object distance: calculated from the printed magnifications -0.5 and -1.
- Stop: 3.3 mm in front of the seventh surface of the patent, at all distances. It is a row of its
  own here, so the numbers of the surfaces behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.