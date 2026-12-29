# Zoom lens, 11 elements, 39 to 154.475 mm, f/4.54 to 11

- lens: US5630181A/embodiment-6
- source: US5630181A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 154.475
- f_number: 4.54 to 11
- half_field_deg: 29 to 7.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 to 154.475 mm at f/4.54 to 11, with a
half field of 29 to 7.81 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.54 | 29 | 1.515 | 4.3642 | 2.5795 | 16.5814 | 7.958478 |
| 2 | 75.6863 | 7.06 | 15.49 | 12.8299 | 2.6094 | 4.3343 | 9.013 | 27.96386 |
| 3 | 113.7126 | 9.2 | 10.51 | 19.7905 | 2.034 | 4.9097 | 4.8237 | 46.76088 |
| 4 | 154.4748 | 11 | 7.81 | 25.6744 | 1.8937 | 5.05 | 1.6412 | 64.92697 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.0718 | 4.292 | 1.48749 / 70.41 | element 1 |
| 2 | -41.5924 | 1.389 | 1.84666 / 23.82 | element 2 |
| 3 | -70.1285 | d3 | air |  |
| 4 | -37.8468 | 1.01 | 1.80411 / 46.54 | element 3 |
| 5 | 24.5915 | 1.01 | air |  |
| 6 | 18.9446 | 2.651 | 1.80458 / 25.5 | element 4 |
| 7 | -124.5855 | 0.758 | air |  |
| 8 | -21.4527 | 1.01 | 1.80411 / 46.54 | element 5 |
| 9 | 3981.5402 | d9 | air |  |
| 10 | -402.4306 | 2.02 | 1.5168 / 64.2 | element 6 |
| 11 | -18.7015 | d11 | air |  |
| 12 | infinity | 1.136 | air | stop |
| 13 | 23.7524 | 4.166 | 1.48749 / 70.41 | element 7 |
| 14 | -12.0033 | 1.263 | 1.84666 / 23.82 | element 8 |
| 15 | -22.7267 | d15 | air |  |
| 16 | -54.499 | 3.409 | 1.84666 / 23.82 | element 9 |
| 17 | -18.7464 | 1.199 | air |  |
| 18 | -21.7131 | 1.263 | 1.84042 / 43.35 | element 10 |
| 19 | -91.7206 | 4.482 | air |  |
| 20 | -13.4814 | 1.515 | 1.80411 / 46.54 | element 11 |
| 21 | -46.4045 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 75.6863 | mm | 0.303 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 113.7126 | mm | 0.455 | printed | lens table of Embodiment 6 in text.md |
| f_4 | focal length | position 4 | 154.4748 | mm | 0.618 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9576 | mm | 0.0318 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.9591 | mm | 0.112 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.7499 | mm | 0.187 | printed | lens table of Embodiment 6 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 64.9067 | mm | 0.26 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
