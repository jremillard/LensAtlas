# Zoom lens, 11 elements, 100 to 190.975 mm, f/3.5

- lens: US4169660A/embodiment-5
- source: US4169660A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.975
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 11 elements
with spherical surfaces only. The focal length is 100 to 190.975 mm at f/3.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | not given | 91.4175 | 121.592854 |
| 2 | 137.404 | 3.5 | not given | 39.3864 | 147.365915 |
| 3 | 190.975 | 3.5 | not given | 0.3654 | 184.264438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.079 | 18.6 | 1.60311 / 60.7 | element 1 |
| 2 | 8785.22 | 3.9 | air |  |
| 3 | 847.055 | 4.2 | 1.6935 / 53.4 | element 2 |
| 4 | 66.572 | 18.9 | air |  |
| 5 | 562.782 | 4.2 | 1.713 / 53.9 | element 3 |
| 6 | 128.685 | 16 | air |  |
| 7 | 97.596 | 16.7 | 1.59507 / 35.6 | element 4 |
| 8 | 6520.952 | 2.5 | 1.58913 / 61.2 | element 5 |
| 9 | 239.914 | d9 | air |  |
| 10 | 274.822 | 9.7 | 1.62041 / 60.3 | element 6 |
| 11 | -245.372 | 2.8 | 1.80518 / 25.5 | element 7 |
| 12 | -527.7 | 0.3 | air |  |
| 13 | 78.69 | 13.6 | 1.51454 / 54.6 | element 8 |
| 14 | 776.541 | 0.3 | air |  |
| 15 | 53.662 | 12.5 | 1.51823 / 59 | element 9 |
| 16 | 98.753 | 11.4 | air |  |
| 17 | 556.455 | 3.6 | 1.80518 / 25.5 | element 10 |
| 18 | 46.886 | 14.4 | air |  |
| 19 | 157.306 | 10.5 | 1.66446 / 35.9 | element 11 |
| 20 | -157.664 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 121.7277 | mm | 0.487 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 137.404 | mm | 0.55 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 147.548 | mm | 0.59 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 190.975 | mm | 0.764 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 184.528 | mm | 0.738 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 20 is printed as 157.664 and taken as -157.664. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
