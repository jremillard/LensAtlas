# Zoom lens, 10 elements, 0.94 to 1.22 mm, f/5.4 to 5.35

- lens: US9019621B2/data-5
- source: US9019621B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 0.94 to 1.22
- f_number: 5.4 to 5.35
- half_field_deg: 71.36 to 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Objective optical system and observation
apparatus provided with the same". It has 10 elements with spherical surfaces only. The focal length
is 0.94 to 1.22 mm at f/5.4 to 5.35, with a half field of 71.36 to 38.1 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d11 | d15 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.94 | 5.4 | 71.355 | 0.53 | 0.4 | 0.15 | 1.74 | -0.069117 |
| 2 | 1.09 | 5.57 | 50.85 | 0.53 | 0.4 | 0.91 | 0.98 | -0.282023 |
| 3 | 1.23 | 5.4 | 38.285 | 0.53 | 0.4 | 1.73 | 0.16 | -0.625477 |
| 4 | 1.22 | 5.35 | 38.1 | 0.5 | 0.43 | 1.73 | 0.16 | -0.662798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.883 / 40.76 | element 1 |
| 2 | 1.102 | 0.82 | air |  |
| 3 | infinity | 0.31 | 1.514 / 74 |  |
| 4 | infinity | d4 | air |  |
| 5 | 8.21 | 0.6 | 1.51742 / 52.43 | element 2 |
| 6 | 2.334 | d6 | air |  |
| 7 | 6.426 | 1 | 1.51633 / 64.14 | element 3 |
| 8 | -3.085 | 0.25 | air |  |
| 9 | 99.199 | 0.9 | 1.7725 / 49.6 | element 4 |
| 10 | -2.013 | 0.31 | 1.92286 / 18.9 | element 5 |
| 11 | -3.076 | d11 | air |  |
| 12 | infinity | 0.03 | air | stop |
| 13 | infinity | 0.28 | 1.48749 / 70.23 | element 6 |
| 14 | 1.1 | 0.32 | 1.5927 / 35.31 | element 7 |
| 15 | 1.743 | d15 | air |  |
| 16 | 2.558 | 1.45 | 1.48749 / 70.23 | element 8 |
| 17 | -16.397 | 0.16 | air |  |
| 18 | 2.293 | 1.47 | 1.48749 / 70.23 | element 9 |
| 19 | -2.029 | 0.4 | 1.92286 / 18.9 | element 10 |
| 20 | -10.233 | 0.15 | air |  |
| 21 | infinity | 0.4 | 1.523 / 58.5 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 1.6 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.94 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 71.355 deg, position 1 | 0.85 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.09 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.85 deg, position 2 | 0.85 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 1.23 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.285 deg, position 3 | 0.85 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 1.22 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 38.1 deg, position 4 | 0.85 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 0.818458), `ih_3` (calculated 0.741927), `ih_4` (calculated
  0.735324): the printed height may be that of the image sensor, or a rounded field angle.
