# Zoom lens, 9 elements, 6.45 to 12.34 mm, f/3.91

- lens: US7106521B2/embodiment-1
- source: US7106521B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 12.34
- f_number: 3.91
- half_field_deg: 27.25 to 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera with the zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 6.45 to 12.34 mm at f/3.91, with a
half field of 27.25 to 15.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.91 | 27.25 | 0.6 | 7.31 | 1.72 | 3.44 | 1.391244 |
| 2 | 8.78 | 3.91 | not given | 3.66 | 4.26 | 1.67 | 3.49 | 1.395156 |
| 3 | 12.34 | 3.91 | 15.05 | 6.72 | 1.2 | 2.09 | 3.07 | 1.391059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.46 | 3.32 | 1.7725 / 49.6 | element 1 |
| 2 | -89.443 | 0.7 | 1.84666 / 23.9 | element 2 |
| 3 | 89.443 | d3 | air |  |
| 4 | 73.028 | 0.5 | 1.84666 / 23.9 | element 3 |
| 5 | 5.608 | 1.68 | air |  |
| 6 | -18.288 | 0.5 | 1.60311 / 60.6 | element 4 |
| 7 | 5.705 | 2.4 | 1.84666 / 23.9 | element 5 |
| 8 | -57.038 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.56 | 2.31 | 1.83481 / 42.7 | element 6 |
| 11 | -13.475 | 0.21 | air |  |
| 12 | -6.581 | 1.2 | 1.84666 / 23.9 | element 7 |
| 13 | 6.581 | 0.45 | air |  |
| 14 | -49.247 | 1.45 | 1.804 / 46.6 | element 8 |
| 15 | -5.92 | d15 | air |  |
| 16 | 10.774 | 1.14 | 1.7725 / 49.6 | element 9 |
| 17 | 35.333 | d17 | air |  |
| 18 | infinity | 2.21 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.78 | mm | 0.0351 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.34 | mm | 0.0494 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
