# Zoom lens, 16 elements, 28.8 to 290 mm, f/4.1 to 5.8

- lens: US5105311A/embodiment-2
- source: US5105311A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 290
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system having high zoom
ratio ranging to wide field angle". It has 16 elements and one aspheric surface. The focal length is
28.8 to 290 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 1 | 42.863 | 2.953 | 0.3 | 37.497471 |
| 2 | 100 | 5.5 | not given | 37.006 | 20.075 | 1.5 | 1.98 | 64.430804 |
| 3 | 290 | 5.8 | not given | 58.853 | 1.04 | 1.2 | 6.108 | 76.906882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.532 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 69.989 | 9.11 | 1.48749 / 70.15 | element 2 |
| 3 | -362.277 | 0.2 | air |  |
| 4 | 77.898 | 5.5 | 1.497 / 81.61 | element 3 |
| 5 | 315.295 | d5 | air |  |
| 6 | 91.777 | 1.1 | 1.6968 / 55.43 | element 4 |
| 7 | 19.515 | 8.83 | air |  |
| 8 | -30.416 | 1 | 1.83481 / 42.72 | element 5 |
| 9 | 30.013 | 5 | 1.84666 / 23.88 | element 6 |
| 10 | -110.037 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 42.747 | 3.5 | 1.48749 / 70.15 | element 7, asphere |
| 13 | -3334.111 | 0 | air |  |
| 14 | 21.649 | 5 | 1.48749 / 70.15 | element 8 |
| 15 | 68.825 | d15 | air |  |
| 16 | 46.635 | 1.5 | 1.834 / 37.16 | element 9 |
| 17 | 16.015 | 8.05 | 1.48749 / 70.15 | element 10 |
| 18 | 349.629 | 0.2 | air |  |
| 19 | 31.379 | 4.8 | 1.72 / 50.31 | element 11 |
| 20 | -137.742 | d20 | air |  |
| 21 | 276.172 | 5 | 1.80518 / 25.43 | element 12 |
| 22 | -29.725 | 1 | 1.834 / 37.16 | element 13 |
| 23 | 18.386 | 1.28 | air |  |
| 24 | 29.896 | 5.3 | 1.48749 / 70.15 | element 14 |
| 25 | -18.43 | 1.5 | air |  |
| 26 | -16.043 | 1 | 1.83481 / 42.72 | element 15 |
| 27 | 365.446 | 3.7 | 1.71736 / 29.42 | element 16 |
| 28 | -51.668 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -6.4651E-06 | -8.6721E-09 | 3.018E-11 | -1.2534E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
