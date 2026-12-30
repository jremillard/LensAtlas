# Macro lens, 8 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-1
- source: US4786153A
- example: Embodiment 1, in text.md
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
| 1 | infinity | 51.5 | 2.8 | 22.75 | 3.291 | 0.99 | 38.49998 |
| 2 | 135.808 | not given | not given | not given | 7.016 | 3.412 | 59.33028 |
| 3 | 81.6874 | not given | 5.1 | not given | 6.016 | 7.868 | 75.54880 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9126 | 2.5631 | 1.72916 / 54.68 | element 1 |
| 2 | -171.0158 | 0.135 | air |  |
| 3 | 19.7855 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 34.9886 | 0.76 | air |  |
| 5 | 93.2117 | 1.2822 | 1.58267 / 46.33 | element 3 |
| 6 | 16.3528 | d6 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -18.8909 | 3.0858 | 1.7552 / 27.51 | element 4 |
| 9 | 206.0456 | 5.0491 | 1.7725 / 49.66 | element 5 |
| 10 | -23.1076 | 0.165 | air |  |
| 11 | 47.717 | 3.2747 | 1.7725 / 49.66 | element 6 |
| 12 | -139.1554 | d12 | air |  |
| 13 | -377.3011 | 1.5 | 1.51633 / 64.15 | element 7 |
| 14 | 31.4655 | 1.6 | air |  |
| 15 | 315.7777 | 2.6094 | 1.58267 / 46.33 | element 8 |
| 16 | -73.0544 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 5.1 at magnification -1 is the one that the light at the image has.
- Object distance: calculated from the printed magnifications -0.5 and -1.
- Stop: 3 mm in front of the seventh surface of the patent, at all distances. It is a row of its own
  here, so the numbers of the surfaces behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.