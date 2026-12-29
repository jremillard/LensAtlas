# Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 6.83

- lens: US6266189B1/embodiment-2
- source: US6266189B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.6 to 234
- f_number: 4.6 to 6.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 13 elements with spherical surfaces only. The focal length is 82.6 to 234 mm at
f/4.6 to 6.83. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.6 | 4.6 | not given | 3.3 | 2 | 23.629 | 17.85 | 29.182885 |
| 2 | 160 | 5.81 | not given | 23.941 | 4 | 8.887 | 6.911 | 51.326184 |
| 3 | 234 | 6.83 | not given | 31.837 | 6 | 1.306 | 0.874 | 76.785413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.792 | 1.7 | 1.61293 / 36.96 | element 1 |
| 2 | 46.299 | 6.46 | 1.4931 / 83.58 | element 2 |
| 3 | -184.667 | 0.1 | air |  |
| 4 | 50.563 | 3.82 | 1.4931 / 83.58 | element 3 |
| 5 | 241.312 | d5 | air |  |
| 6 | -71.122 | 1.83 | 1.713 / 53.93 | element 4 |
| 7 | 33.113 | 1 | air |  |
| 8 | 20.179 | 2 | 1.51728 / 69.43 | element 5 |
| 9 | 24.487 | d9 | air |  |
| 10 | 30.032 | 1.215 | 1.51728 / 69.43 | element 6 |
| 11 | 19.448 | 1 | air |  |
| 12 | 26.836 | 2.75 | 1.67339 / 29.25 | element 7 |
| 13 | 117.377 | d13 | air | stop |
| 14 | infinity | 1.38 | air |  |
| 15 | 73.885 | 1.3 | 1.84666 / 23.82 | element 8 |
| 16 | 28.089 | 2.46 | air |  |
| 17 | 46.118 | 2.84 | 1.5168 / 64.2 | element 9 |
| 18 | -60.125 | 0.4 | air |  |
| 19 | 34.079 | 4.55 | 1.5168 / 64.2 | element 10 |
| 20 | -44.058 | d20 | air |  |
| 21 | 512.839 | 1.08 | 1.713 / 53.93 | element 11 |
| 22 | 24.541 | 1.54 | air |  |
| 23 | -133.326 | 3.48 | 1.67339 / 29.25 | element 12 |
| 24 | -17.645 | 1.13 | 1.7545 / 51.57 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.6 | mm | 0.33 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
