# Zoom lens, 7 elements, 28.8 to 54.4 mm, f/4.1 to 5.77

- lens: US5969881A/embodiment-2
- source: US5969881A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 54.4
- f_number: 4.1 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 28.8 to 54.4 mm at f/4.1 to 5.77. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 24.105 | 36.039766 |
| 2 | 39.6 | 4.87 | not given | 11.188 | 43.427069 |
| 3 | 54.4 | 5.77 | not given | 1.818 | 53.553896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.13 | 1.4 | 1.67003 / 47.15 | element 1 |
| 2 | 16.413 | 6.1 | air |  |
| 3 | -73.898 | 1.2 | 1.744 / 44.9 | element 2 |
| 4 | 85.672 | 1.1 | air |  |
| 5 | 31.391 | 3.2 | 1.70055 / 30.11 | element 3 |
| 6 | 222.79 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 31.254 | 2.4 | 1.6968 / 55.46 | element 4 |
| 9 | -111.963 | 0.15 | air |  |
| 10 | 14.627 | 3.5 | 1.6228 / 56.91 | element 5 |
| 11 | 25.607 | 2.3 | air |  |
| 12 | -843.462 | 4 | 1.80518 / 25.43 | element 6 |
| 13 | 13.604 | 2 | air |  |
| 14 | 37.222 | 2 | 1.6398 / 34.55 | element 7 |
| 15 | -37.21 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 39.6 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 54.4 | mm | 0.218 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
