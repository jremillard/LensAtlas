# Zoom lens, 13 elements, 16.4 to 27.3 mm, f/4.1

- lens: US5517361A/table-8
- source: US5517361A
- example: Table 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 27.3
- f_number: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements with one aspheric surface. The focal length is 16.4 to 27.3 mm at f/4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4.1 | not given | 18.553 | 6.281 | 7.721 | 39.789 |
| 2 | 24 | 4.1 | not given | 4.145 | 11.087 | 2.916 | 47.797 |
| 3 | 27.3 | 4.1 | not given | 0.916 | 13.115 | 0.888 | 51.178 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.83 | 2.5 | 1.79668 / 45.4 | element 1, asphere |
| 2 | 22.588 | 13 | air |  |
| 3 | 203.139 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 29.159 | 14.2 | air |  |
| 5 | 29.712 | 3.5 | 1.80458 / 25.5 | element 3 |
| 6 | 37.859 | d6 | air |  |
| 7 | 35.294 | 1.3 | 1.80384 / 33.9 | element 4 |
| 8 | 16.316 | 4 | 1.48749 / 70.2 | element 5 |
| 9 | 160.741 | 0.2 | air |  |
| 10 | 35.749 | 3 | 1.60342 / 38.1 | element 6 |
| 11 | -53.604 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -30.014 | 2.5 | 1.69911 / 27.8 | element 7 |
| 14 | -12.979 | 1.5 | 1.64 / 60 | element 8 |
| 15 | 141.312 | d15 | air |  |
| 16 | 29.674 | 3.5 | 1.51823 / 59 | element 9 |
| 17 | -229.981 | 0.1 | air |  |
| 18 | 92.266 | 2 | 1.79504 / 28.6 | element 10 |
| 19 | 28.825 | 2.5 | air |  |
| 20 | -150.071 | 3 | 1.603 / 65.5 | element 11 |
| 21 | -34.756 | 0.1 | air |  |
| 22 | 205.091 | 8 | 1.67025 / 57.6 | element 12 |
| 23 | -15.837 | 1.8 | 1.86074 / 23 | element 13 |
| 24 | -34.904 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.178E-06 | 3.656E-10 | -9.816E-13 | 2.197E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.12 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.14 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 as the conical constant k. That is a sphere, K = 0 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
