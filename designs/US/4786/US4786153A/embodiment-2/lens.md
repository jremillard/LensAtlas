# Macro lens, 8 elements, 51.5 mm, f/2.83

- lens: US4786153A/embodiment-2
- source: US4786153A
- example: Embodiment 2, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.83
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A macro lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.83, with a half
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
| 1 | infinity | 51.5 | 2.83 | 22.75 | 3.6 | 0.727 | 38.49969 |
| 2 | 136.063 | not given | not given | not given | 7.52 | 2.496 | 60.72309 |
| 3 | 81.2467 | not given | 5.11 | not given | 7.32 | 6.935 | 77.42083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.3184 | 2.5451 | 1.717 / 47.94 | element 1 |
| 2 | -153.3443 | 0.135 | air |  |
| 3 | 19.1789 | 3.15 | 1.7859 / 44.18 | element 2 |
| 4 | 34.3091 | 0.68 | air |  |
| 5 | 83.1414 | 1.299 | 1.60342 / 38.01 | element 3 |
| 6 | 15.439 | d6 | air |  |
| 7 | infinity | 3.3 | air | stop |
| 8 | -16.4628 | 2.5017 | 1.7552 / 27.51 | element 4 |
| 9 | -155.476 | 5.0909 | 1.7725 / 49.66 | element 5 |
| 10 | -20.4045 | 0.165 | air |  |
| 11 | 48.3531 | 3.1648 | 1.713 / 53.84 | element 6 |
| 12 | -99.7993 | d12 | air |  |
| 13 | 153.8758 | 1.59 | 1.60729 / 59.38 | element 7 |
| 14 | 30.8977 | 1.83 | air |  |
| 15 | 171.8386 | 2.6597 | 1.60342 / 38.01 | element 8 |
| 16 | -135.5035 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 5.11 at magnification -1 is the one that the light at the image has.
- Object distance: calculated from the printed magnifications -0.5 and -1.
- Stop: 3.3 mm in front of the seventh surface of the patent, at all distances. It is a row of its
  own here, so the numbers of the surfaces behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.