# Zoom lens, 9 elements, 146.1 to 113.3 mm, f/12.3 to 9.5

- lens: US5731911A/embodiment-1
- source: US5731911A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 146.1 to 113.3
- f_number: 12.3 to 9.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 146.1 to 113.3 mm at f/12.3 to 9.5. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 146.1 | 12.3 | not given | 0.12 | 19.76 | 40 | -7.684401 |
| 2 | 113.3 | 9.5 | not given | 19.06 | 18.23 | 22.59 | 2.252019 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.36 | 3.3 | 1.6129 / 37 | element 1 |
| 2 | -100.72 | 1.12 | 1.85 / 40 | element 2 |
| 3 | 18.36 | 1.81 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 23.88 | 7.2 | 1.5173 / 69.4 | element 3 |
| 6 | -41.35 | 2.37 | 1.8335 / 21 | element 4 |
| 7 | -89.1 | 1.18 | air |  |
| 8 | 79.63 | 2.97 | 1.6204 / 60.3 | element 5 |
| 9 | 307.26 | 3.46 | air |  |
| 10 | 30.31 | 6.42 | 1.5927 / 35.5 | element 6 |
| 11 | -22.72 | 2.17 | 1.85 / 40 | element 7 |
| 12 | 34.71 | d12 | air |  |
| 13 | -15.15 | 4.68 | 1.7292 / 54.7 | element 8 |
| 14 | -46.4 | 8 | air |  |
| 15 | 249.73 | 5.36 | 1.7006 / 30.1 | element 9 |
| 16 | -87.25 | d16 | air |  |
| 17 | infinity | 3 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 146.1 | mm | 0.584 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 113.3 | mm | 0.453 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
