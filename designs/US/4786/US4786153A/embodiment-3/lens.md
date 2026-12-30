# Macro lens, 8 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-3
- source: US4786153A
- example: Embodiment 3, in text.md
- type: macro lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.8
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A macro lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.8, with a half field
of 22.75 degrees.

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
| 1 | infinity | 51.5 | 2.8 | 22.75 | 3.291 | 0.99 | 38.52137 |
| 2 | 134.806 | not given | not given | not given | 7.152 | 4.715 | 56.87992 |
| 3 | 81.6324 | not given | 5.19 | not given | 7.127 | 8.399 | 74.53720 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.9792 | 2.5631 | 1.72916 / 54.68 | element 1 |
| 2 | -100.8477 | 0.135 | air |  |
| 3 | 19.6669 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 46.5278 | 1.0165 | air |  |
| 5 | 370.0493 | 1.2822 | 1.58267 / 46.33 | element 3 |
| 6 | 16.1179 | d6 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -17.9561 | 2 | 1.7552 / 27.51 | element 4 |
| 9 | -359.33 | 4 | 1.7725 / 49.66 | element 5 |
| 10 | -21.1552 | 0.165 | air |  |
| 11 | 58.776 | 3.2747 | 1.7725 / 49.66 | element 6 |
| 12 | -74.8374 | d12 | air |  |
| 13 | -303.7594 | 1.5 | 1.51633 / 64.15 | element 7 |
| 14 | 34.8188 | 1.8245 | air |  |
| 15 | -379.9382 | 2.5841 | 1.56732 / 42.83 | element 8 |
| 16 | -57.1724 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 3 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 5.19 at magnification -1 is the one that the light at the image has.
- Object distance: calculated from the printed magnifications -0.5 and -1.
- Stop: 3 mm in front of the seventh surface of the patent, at all distances. It is a row of its own
  here, so the numbers of the surfaces behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.