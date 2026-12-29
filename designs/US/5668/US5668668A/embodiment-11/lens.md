# Zoom lens, 10 elements, 41 to 78 mm, f/4.1 to 6.01

- lens: US5668668A/embodiment-11
- source: US5668668A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41 to 78
- f_number: 4.1 to 6.01
- half_field_deg: 29.04 to 15.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 10
elements with spherical surfaces only. The focal length is 41 to 78 mm at f/4.1 to 6.01, with a half
field of 29.04 to 15.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 41 | 4.1 | 29.04 | 29.8535 | 10.00955 | 6.99989 | 40.035918 |
| 2 | 55 | 4.82 | 21.645 | 16.02182 | 14.11697 | 16.72415 | 40.036305 |
| 3 | 78 | 6.01 | 15.385 | 3.99996 | 10.05648 | 32.8065 | 40.037049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.1797 | 1.7 | 1.6516 / 58.5 | element 1 |
| 2 | 19.0753 | 9 | air |  |
| 3 | -102.6072 | 1.2 | 1.6968 / 55.6 | element 2 |
| 4 | -402.8601 | 0.5 | air |  |
| 5 | 23.8515 | 3.6 | 1.69895 / 30 | element 3 |
| 6 | 30.4342 | d6 | air |  |
| 7 | 26.5142 | 4 | 1.6228 / 57 | element 4 |
| 8 | -45 | 1 | 1.67163 / 38.8 | element 5 |
| 9 | 3813.9157 | 1 | air |  |
| 10 | 18.6686 | 1 | 1.90265 / 35.7 | element 6 |
| 11 | 15.1761 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 15.9858 | 4 | 1.552 / 49.7 | element 7 |
| 14 | 138.2929 | 1.5 | air |  |
| 15 | -153.5728 | 6 | 1.7495 / 35.2 | element 8 |
| 16 | 15.3828 | 2 | air |  |
| 17 | 27.3218 | 4.5 | 1.67003 / 47.2 | element 9 |
| 18 | -89.4819 | d18 | air |  |
| 19 | 355.8035 | 1.2526 | 1.64 / 60 | element 10 |
| 20 | 124.5345 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
