# Zoom lens, 12 elements, 82.2 to 233.6 mm, f/4.69 to 6.03

- lens: US6266189B1/embodiment-13
- source: US6266189B1
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.2 to 233.6
- f_number: 4.69 to 6.03
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 12 elements with spherical surfaces only. The focal length is 82.2 to 233.6 mm at
f/4.69 to 6.03. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 82.2 | 4.69 | not given | 3.3 | 22.35 | 20.13 | 29.185798 |
| 2 | 160 | 5.81 | not given | 26.71 | 6.417 | 8.855 | 51.280345 |
| 3 | 233.6 | 6.03 | not given | 38.554 | 1.036 | 0.874 | 69.329842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.492 | 1.7 | 1.61293 / 36.96 | element 1 |
| 2 | 50.42 | 6.46 | 1.4931 / 83.58 | element 2 |
| 3 | -246.009 | 0.1 | air |  |
| 4 | 49.684 | 3.82 | 1.4931 / 83.58 | element 3 |
| 5 | 239.154 | d5 | air |  |
| 6 | -61.101 | 1.83 | 1.713 / 53.93 | element 4 |
| 7 | 48.903 | 4 | air |  |
| 8 | 59.747 | 1.215 | 1.51728 / 69.43 | element 5 |
| 9 | 30.253 | 1 | air |  |
| 10 | 37.07 | 2.75 | 1.67339 / 29.25 | element 6 |
| 11 | -570.337 | d11 | air | stop |
| 12 | infinity | 1.38 | air |  |
| 13 | 75.177 | 1.3 | 1.84666 / 23.82 | element 7 |
| 14 | 25.91 | 2.46 | air |  |
| 15 | 49.949 | 2.84 | 1.5168 / 64.2 | element 8 |
| 16 | -80.657 | 0.4 | air |  |
| 17 | 31.812 | 4.55 | 1.5168 / 64.2 | element 9 |
| 18 | -37.178 | d18 | air |  |
| 19 | 183.147 | 1.08 | 1.713 / 53.93 | element 10 |
| 20 | 23.293 | 1.54 | air |  |
| 21 | -137.477 | 3.48 | 1.67339 / 29.25 | element 11 |
| 22 | -17.437 | 1.13 | 1.7545 / 51.57 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.2 | mm | 0.329 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 233.6 | mm | 0.934 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
