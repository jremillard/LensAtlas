# Zoom lens, 12 elements, 38.62 to 121.25 mm, f/4.4 to 9

- lens: US5717526A/embodiment-2
- source: US5717526A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.62 to 121.25
- f_number: 4.4 to 9
- half_field_deg: 29.67 to 9.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements with spherical surfaces only. The focal length is 38.62 to 121.25 mm at f/4.4 to 9, with a
half field of 29.67 to 9.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d10 | d12 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.62 | 4.4 | 29.67 | 2.125 | 1.3442 | 5.0616 | 2.5942 | 16.8325 | 9.374434 |
| 2 | 75 | 6.8 | 15.585 | 11.783 | 2.5176 | 2.7148 | 3.7676 | 10.6206 | 27.17989 |
| 3 | 121.25 | 9 | 9.825 | 19.1049 | 3.25 | 1.25 | 4.5 | 6.4559 | 45.777111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.1112 | 4.25 | 1.5186 / 69.98 | element 1 |
| 2 | -42.7469 | 1.25 | 1.86074 / 23.01 | element 2 |
| 3 | -75.8366 | d3 | air |  |
| 4 | -36.0071 | 1.125 | 1.835 / 42.97 | element 3 |
| 5 | 21.9501 | 0.875 | air |  |
| 6 | 18.8754 | 2.875 | 1.7552 / 27.53 | element 4 |
| 7 | -48.9209 | d7 | air |  |
| 8 | -22.4434 | 1.125 | 1.835 / 42.97 | element 5 |
| 9 | 51.102 | 2.625 | 1.80518 / 25.46 | element 6 |
| 10 | 167.037 | d10 | air |  |
| 11 | 149.242 | 2.125 | 1.5168 / 64.1 | element 7 |
| 12 | -20.9 | d12 | air |  |
| 13 | infinity | 2.25 | air | stop |
| 14 | 22.3537 | 3.75 | 1.5186 / 69.98 | element 8 |
| 15 | -14.6313 | 1.125 | 1.80458 / 25.5 | element 9 |
| 16 | -34.5583 | d16 | air |  |
| 17 | -161.2944 | 3.375 | 1.86074 / 23.01 | element 10 |
| 18 | -23.198 | 0.208 | air |  |
| 19 | -45.4744 | 1.25 | 1.835 / 42.97 | element 11 |
| 20 | 154.3071 | 4.827 | air |  |
| 21 | -12.5815 | 1.375 | 1.835 / 42.97 | element 12 |
| 22 | -54.1832 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.62 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.375 | mm | 0.0375 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.1811 | mm | 0.109 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 121.25 | mm | 0.485 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.7793 | mm | 0.183 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
