# Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6

- lens: US4198128A/embodiment-2
- source: US4198128A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 68.2 to 36
- f_number: 3.6
- half_field_deg: 17.5 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Wide angle zoom lens system". It has
8 elements with spherical surfaces only. The focal length is 68.2 to 36 mm at f/3.6, with a half
field of 17.5 to 31.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 68.2 | 3.6 | 17.5 | 1.6 | 65.155681 |
| 2 | 36 | 3.6 | 31.5 | 38.37 | 44.840045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 344.26 | 3.6 | 1.7495 / 50.1 | element 1 |
| 2 | -194.18 | 0.1 | air |  |
| 3 | -1688.9 | 2 | 1.7495 / 50.1 | element 2 |
| 4 | 25.85 | 11.04 | air |  |
| 5 | 30.41 | 3 | 1.8052 / 25.4 | element 3 |
| 6 | 39.77 | d6 | air |  |
| 7 | 41.7 | 2.6 | 1.6214 / 61.3 | element 4 |
| 8 | 112.3 | 0.1 | air |  |
| 9 | 33.86 | 3.5 | 1.6214 / 61.3 | element 5 |
| 10 | 139.33 | 0.1 | air |  |
| 11 | 26.46 | 3.5 | 1.6214 / 61.3 | element 6 |
| 12 | 84.2 | 4.63 | air |  |
| 13 | -141.36 | 2.2 | 1.8052 / 25.4 | element 7 |
| 14 | 19.63 | 4 | air |  |
| 15 | 102.37 | 3 | 1.683 / 31.5 | element 8 |
| 16 | -38.27 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as -168.89 and taken as -1688.9. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
