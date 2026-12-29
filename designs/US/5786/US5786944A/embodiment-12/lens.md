# Zoom lens, 7 elements, 82 to 158 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-12
- source: US5786944A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 82 to 158 mm at f/4.6 to 5.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.429 | 17.23 | 29.269175 |
| 2 | 120 | 5.2 | not given | 18.174 | 7.079 | 51.764929 |
| 3 | 158 | 5.8 | not given | 23.493 | 1 | 75.950266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.656 | 5.13 | 1.708 / 53.23 | element 1 |
| 2 | -120.408 | 0.86 | air |  |
| 3 | -132.51 | 1 | 1.74 / 31.72 | element 2 |
| 4 | 75.976 | d4 | air |  |
| 5 | -34.22 | 1 | 1.48749 / 70.44 | element 3 |
| 6 | -73.401 | 12.9 | air |  |
| 7 | infinity | 5.68 | air | stop |
| 8 | 159.548 | 2.58 | 1.77 / 48.92 | element 4 |
| 9 | -24.967 | 0.9 | air |  |
| 10 | -21.289 | 0.95 | 1.84666 / 24.51 | element 5 |
| 11 | -34.151 | d11 | air |  |
| 12 | -29.184 | 1.48 | 1.7985 / 22.6 | element 6 |
| 13 | -20.039 | 0.1 | air |  |
| 14 | -21.828 | 0.95 | 1.7545 / 51.57 | element 7 |
| 15 | 2732.017 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
