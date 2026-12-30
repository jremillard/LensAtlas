# Macro lens, 7 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-6
- source: US4786153A
- example: Embodiment 6, in text.md
- type: macro lens
- elements: 7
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
has 7 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.8, with a half field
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

| position | object distance | focal length | F-number | half field (deg) | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 51.5 | 2.8 | 22.75 | 4.302 | 0.6 | 38.50040 |
| 2 | 132.879 | not given | not given | not given | 4.823 | 2.417 | 60.38830 |
| 3 | 79.9281 | not given | 5.22 | not given | 4.802 | 6.206 | 77.09694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5017 | 3.6069 | 1.72916 / 54.68 | element 1 |
| 2 | 1165.0549 | 0.135 | air |  |
| 3 | 18.9963 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 29.6782 | 1.4 | air |  |
| 5 | 90.0652 | 1.7 | 1.65016 / 39.39 | element 3 |
| 6 | 12.8155 | d6 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -11.5012 | 1.85 | 1.80518 / 25.43 | element 4 |
| 9 | -14.3165 | 0.15 | air |  |
| 10 | 62.8013 | 4 | 1.72916 / 54.68 | element 5 |
| 11 | -24.7292 | d11 | air |  |
| 12 | -118.5352 | 1.4 | 1.58144 / 40.75 | element 6 |
| 13 | 31.9202 | 1.6 | air |  |
| 14 | -392.9991 | 3.144 | 1.58913 / 60.97 | element 7 |
| 15 | -37.28 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 6 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 5.22 at magnification -1 is the one that the light at the image has.
- Object distance: calculated from the printed magnifications -0.5 and -1.
- Stop: 4 mm in front of the seventh surface of the patent, at all distances. It is a row of its own
  here, so the numbers of the surfaces behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.