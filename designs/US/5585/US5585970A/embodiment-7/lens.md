# Zoom lens, 13 elements, 24.7 to 116.998 mm, f/3.81 to 5.83

- lens: US5585970A/embodiment-7
- source: US5585970A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.998
- f_number: 3.81 to 5.83
- half_field_deg: 42.9 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 13
elements and 2 aspheric surfaces. The focal length is 24.7 to 116.998 mm at f/3.81 to 5.83, with a
half field of 42.9 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6998 | 3.81 | 42.9 | 47.9962 | 0.8807 | 19.6307 | 37.934383 |
| 2 | 48.9994 | not given | not given | 17.2434 | 8.3246 | 11.4171 | 56.413863 |
| 3 | 116.9981 | 5.83 | 10.3 | 0.882 | 27.0244 | 0.9108 | 93.569936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -201.6716 | 1.7 | 1.744 / 45.06 | element 1 |
| 2 | 26.9346 | 4.8095 | air | asphere |
| 3 | 50.6776 | 6.5 | 1.80518 / 25.36 | element 2 |
| 4 | -208.1603 | 1.5 | 1.62041 / 60.35 | element 3 |
| 5 | 39.5855 | d5 | air |  |
| 6 | 38.8378 | 1 | 1.80518 / 25.36 | element 4 |
| 7 | 26.9488 | 5.4843 | 1.48749 / 70.24 | element 5 |
| 8 | -319.9544 | 0.1 | air |  |
| 9 | 41.017 | 6.6185 | 1.48749 / 70.24 | element 6 |
| 10 | -37.0346 | 1 | 1.8306 / 36.54 | element 7 |
| 11 | -133.8048 | 0.1 | air |  |
| 12 | 42.6802 | 3.8492 | 1.62041 / 60.35 | element 8 |
| 13 | -375.5904 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -107.5493 | 3.027 | 1.7552 / 27.64 | element 9 |
| 16 | -25.665 | 1 | 1.51454 / 54.62 | element 10 |
| 17 | 56.8089 | 1.6638 | air |  |
| 18 | -60.2616 | 1 | 1.744 / 45.06 | element 11 |
| 19 | 417.0931 | d19 | air |  |
| 20 | 50.0836 | 4.23 | 1.48749 / 70.45 | element 12 |
| 21 | -35.444 | 0.8 | air | asphere |
| 22 | -30.7404 | 1 | 1.80518 / 25.36 | element 13 |
| 23 | -52.3046 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.887E-06 | -6.719E-09 | 1.4E-12 | -1.32E-14 |
| 21 | 0 | 1.593E-05 | 1.829E-08 | -1.448E-11 | 1.429E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6998 | mm | 0.0988 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9344 | mm | 0.152 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 48.9994 | mm | 0.196 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.4139 | mm | 0.226 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 116.9981 | mm | 0.468 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 93.5704 | mm | 0.374 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
