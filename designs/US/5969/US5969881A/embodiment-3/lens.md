# Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.77

- lens: US5969881A/embodiment-3
- source: US5969881A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.6 to 55
- f_number: 4.1 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 28.6 to 55 mm at f/4.1 to 5.77. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 28.6 | 4.1 | not given | 23.803 | 35.997961 |
| 2 | 40 | 4.87 | not given | 10.264 | 43.926911 |
| 3 | 55 | 5.77 | not given | 1 | 54.359909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.891 | 1.1 | 1.66998 / 39.23 | element 1 |
| 2 | 17.973 | 5.945 | air |  |
| 3 | -189.501 | 1.1 | 1.744 / 44.9 | element 2 |
| 4 | 32.039 | 1.973 | air |  |
| 5 | 27.926 | 2.936 | 1.71736 / 29.42 | element 3 |
| 6 | 328.874 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 31.338 | 1.805 | 1.6968 / 56.47 | element 4 |
| 9 | -312.039 | 0.101 | air |  |
| 10 | 14.569 | 3.438 | 1.60311 / 60.74 | element 5 |
| 11 | 40.719 | 0.371 | air |  |
| 12 | 375.14 | 6 | 1.807 / 39.79 | element 6 |
| 13 | 12.883 | 1.112 | air |  |
| 14 | 40.741 | 5.627 | 1.60311 / 60.74 | element 7 |
| 15 | -12.4 | 1.04 | 1.6398 / 34.55 | element 8 |
| 16 | -31.443 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
