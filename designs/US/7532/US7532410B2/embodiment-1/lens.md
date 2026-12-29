# Zoom lens, 12 elements, 14.68 to 17.62 mm, f/1.6 to 1.83

- lens: US7532410B2/embodiment-1
- source: US7532410B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 14.68 to 17.62
- f_number: 1.6 to 1.83
- half_field_deg: 28.7 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Projecting zoom lens and projection type display
device". It has 12 elements with spherical surfaces only. The focal length is 14.68 to 17.62 mm at
f/1.6 to 1.83, with a half field of 28.7 to 24.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d14 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.68 | 1.6 | 28.7 | 7.47 | 22.44 | 0.98 | 0.92 | -0.119265 |
| 2 | 17.62 | 1.83 | 24.4 | 1 | 21.49 | 5.8 | 3.51 | -0.16886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.338 | 3.98 | 1.7725 / 49.6 | element 1 |
| 2 | -518.142 | 0.2 | air |  |
| 3 | 43.119 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 16.413 | 6.69 | air |  |
| 5 | -36.852 | 1.5 | 1.8061 / 33.3 | element 3 |
| 6 | 33.188 | 9.3 | air |  |
| 7 | -68.82 | 2.9 | 1.72825 / 28.3 | element 4 |
| 8 | -30.826 | d8 | air |  |
| 9 | 64.312 | 3.4 | 1.834 / 37.2 | element 5 |
| 10 | -85.737 | d10 | air |  |
| 11 | -207.056 | 1.1 | 1.84666 / 23.8 | element 6 |
| 12 | 97.404 | 0.21 | air |  |
| 13 | 53.243 | 4.1 | 1.60311 / 60.6 | element 7 |
| 14 | -30.505 | d14 | air |  |
| 15 | 20.287 | 1.2 | 1.60342 / 38 | element 8 |
| 16 | 14.445 | 5.09 | air |  |
| 17 | -13.137 | 1.2 | 1.8061 / 33.3 | element 9 |
| 18 | 51.222 | 5.97 | 1.60311 / 60.6 | element 10 |
| 19 | -20.096 | 0.2 | air |  |
| 20 | 138.565 | 5.12 | 1.56384 / 60.8 | element 11 |
| 21 | -27.4 | d21 | air |  |
| 22 | 51.568 | 4.61 | 1.60311 / 60.6 | element 12 |
| 23 | -62.598 | 11 | air |  |
| 24 | infinity | 24.2 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.68 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.62 | mm | 0.0705 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
