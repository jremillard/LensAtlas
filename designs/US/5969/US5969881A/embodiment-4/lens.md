# Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.78

- lens: US5969881A/embodiment-4
- source: US5969881A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.6 to 55
- f_number: 4.1 to 5.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 28.6 to 55 mm at f/4.1 to 5.78. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 28.6 | 4.1 | not given | 24.105 | 36.083092 |
| 2 | 46 | 5.2 | not given | 6.055 | 47.487657 |
| 3 | 55 | 5.78 | not given | 1.2 | 53.387249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.836 | 1.4 | 1.66608 / 47.95 | element 1 |
| 2 | 14.249 | 6.1 | air |  |
| 3 | -143.887 | 1.2 | 1.744 / 44.9 | element 2 |
| 4 | 52.864 | 1.1 | air |  |
| 5 | 23.497 | 3.2 | 1.70055 / 30.11 | element 3 |
| 6 | 54.106 | d6 | air |  |
| 7 | 119.215 | 2 | 1.6968 / 55.46 | element 4 |
| 8 | -20 | 0.5 | 1.70055 / 30.11 | element 5 |
| 9 | -49.816 | 0.5 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 14.998 | 3 | 1.64769 / 33.88 | element 6 |
| 12 | 422.674 | 2.3 | air |  |
| 13 | -46.55 | 3.5 | 1.80518 / 25.43 | element 7 |
| 14 | 15.876 | 2 | air |  |
| 15 | -194.047 | 2 | 1.64769 / 33.88 | element 8 |
| 16 | -19.231 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
