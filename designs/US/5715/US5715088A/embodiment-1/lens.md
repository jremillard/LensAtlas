# Zoom lens, 12 elements, 83.741 to 191 mm, f/4.73 to 5.62

- lens: US5715088A/embodiment-1
- source: US5715088A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 83.741 to 191
- f_number: 4.73 to 5.62
- half_field_deg: 14.75 to 6.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with function of reducing image
vibration". It has 12 elements with spherical surfaces only. The focal length is 83.741 to 191 mm at
f/4.73 to 5.62, with a half field of 14.75 to 6.31 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.5876 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 83.741 | 4.73 | 14.75 | 1.615 | 22.925 | 45.20099 |
| 2 | 191 | 5.62 | 6.31 | 34.484 | 6.526 | 61.596814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145 | 4 | 1.5168 | element 1 |
| 2 | -321.689 | 0.115 | air |  |
| 3 | 90.294 | 2 | 1.80458 | element 2 |
| 4 | 51.457 | 7 | 1.5168 | element 3 |
| 5 | 3697.266 | d5 | air |  |
| 6 | -101.03 | 1.2 | 1.6516 | element 4 |
| 7 | 23.252 | 3.5 | 1.86074 | element 5 |
| 8 | 47.217 | 4.83 | air |  |
| 9 | -54.312 | 1 | 1.6516 | element 6 |
| 10 | 248.593 | d10 | air |  |
| 11 | 103.677 | 5.175 | 1.50137 | element 7 |
| 12 | -47.132 | 0.23 | air |  |
| 13 | 79.84 | 6.095 | 1.5186 | element 8 |
| 14 | -36.209 | 1.61 | 1.7552 | element 9 |
| 15 | -776.898 | 0.92 | air |  |
| 16 | 32.828 | 4.14 | 1.713 | element 10 |
| 17 | 51.637 | 46.23 | air |  |
| 18 | -19.967 | 2.415 | 1.76684 | element 11 |
| 19 | -39.758 | 0.23 | air |  |
| 20 | -276.987 | 3.22 | 1.72825 | element 12 |
| 21 | -52.023 | d21 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.741 | mm | 0.335 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.202 | mm | 0.181 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 191 | mm | 0.764 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.601 | mm | 0.246 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture stop is in the third lens group. The patent gives no distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
