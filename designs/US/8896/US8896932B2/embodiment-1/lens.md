# Zoom lens, 13 elements, 56.6 to 291 mm, f/4 to 6.25

- lens: US8896932B2/embodiment-1
- source: US8896932B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 291
- f_number: 4 to 6.25
- half_field_deg: 14.4 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements with spherical surfaces only. The focal length is 56.6 to 291 mm at f/4 to 6.25, with a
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
| 1 | 56.6 | 4 | 14.4 | 5 | 37.217 | 45.058037 |
| 2 | 150 | 4.74 | 5.3 | 39.03 | 17.114 | 58.827794 |
| 3 | 291 | 6.25 | 2.8 | 46.925 | 1 | 87.223504 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.814 | 5.272 | 1.618 / 63.39 | element 1 |
| 2 | -2792.763 | 0.25 | air |  |
| 3 | 78.123 | 2.531 | 1.90366 / 31.32 | element 2 |
| 4 | 45.117 | 7.019 | 1.48749 / 70.44 | element 3 |
| 5 | 509.707 | d5 | air |  |
| 6 | -447.504 | 1.1 | 1.72916 / 54.67 | element 4 |
| 7 | 21.398 | 2.268 | 1.92286 / 20.88 | element 5 |
| 8 | 39.389 | 3.614 | air |  |
| 9 | -37.68 | 1.1 | 1.83481 / 42.72 | element 6 |
| 10 | -256.905 | d10 | air |  |
| 11 | 32.249 | 4.985 | 1.48749 / 70.44 | element 7 |
| 12 | -76.065 | 0.15 | air |  |
| 13 | 58.146 | 2.5 | 1.618 / 63.39 | element 8 |
| 14 | -382.326 | 1.5 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 31.206 | 2.685 | 1.497 / 81.61 | element 9 |
| 17 | 328.805 | 1.314 | air |  |
| 18 | -65.914 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 105.192 | 15.279 | air |  |
| 20 | 100 | 2.747 | 1.68893 / 31.16 | element 11 |
| 21 | -27.266 | 0.7 | 1.83481 / 42.72 | element 12 |
| 22 | 20 | 5.206 | air |  |
| 23 | 31.922 | 3.134 | 1.59551 / 39.22 | element 13 |
| 24 | -84.916 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
