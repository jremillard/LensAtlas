# Zoom lens, 13 elements, 56.6 to 291 mm, f/4.11 to 6.31

- lens: US8896932B2/embodiment-3
- source: US8896932B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 291
- f_number: 4.11 to 6.31
- half_field_deg: 14.4 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements with spherical surfaces only. The focal length is 56.6 to 291 mm at f/4.11 to 6.31, with a
half field of 14.4 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d24 |
|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.11 | 14.4 | 5 | 41.086 | 43.812813 |
| 2 | 151.8 | 4.82 | 5.2 | 39.779 | 18.664 | 56.439785 |
| 3 | 291 | 6.31 | 2.8 | 47.242 | 1 | 83.474873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.105 | 5.253 | 1.618 / 63.39 | element 1 |
| 2 | -2630.06 | 0.15 | air |  |
| 3 | 79.093 | 2.198 | 1.90366 / 31.32 | element 2 |
| 4 | 45.902 | 7 | 1.48749 / 70.44 | element 3 |
| 5 | 516.215 | d5 | air |  |
| 6 | -230.97 | 1.1 | 1.7433 / 49.22 | element 4 |
| 7 | 22.067 | 3.003 | 1.92286 / 20.88 | element 5 |
| 8 | 49.229 | 3.374 | air |  |
| 9 | -48.394 | 1.1 | 1.834 / 37.34 | element 6 |
| 10 | 390.797 | d10 | air |  |
| 11 | 31.812 | 4.575 | 1.497 / 81.61 | element 7 |
| 12 | -85.256 | 0.15 | air |  |
| 13 | 57.578 | 2.5 | 1.618 / 63.39 | element 8 |
| 14 | -500 | 1.5 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 32.561 | 2.144 | 1.497 / 81.61 | element 9 |
| 17 | 114.513 | 1.453 | air |  |
| 18 | -69.713 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 176.408 | 15.504 | air |  |
| 20 | 69.529 | 2.991 | 1.69895 / 30.05 | element 11 |
| 21 | -20.879 | 0.7 | 1.834 / 37.34 | element 12 |
| 22 | 20 | 6.486 | air |  |
| 23 | 33.895 | 2.5 | 1.6398 / 34.57 | element 13 |
| 24 | -196.93 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 151.8 | mm | 0.607 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
