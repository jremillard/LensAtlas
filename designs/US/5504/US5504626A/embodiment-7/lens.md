# Zoom lens, 12 elements, 29 to 102 mm, f/4.6 to 5.84

- lens: US5504626A/embodiment-7
- source: US5504626A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 102
- f_number: 4.6 to 5.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
vari-focal ratio". It has 12 elements and one aspheric surface. The focal length is 29 to 102 mm at
f/4.6 to 5.84. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.6 | not given | 25.5198 | 22.9835 | 15.6935 | 38.500434 |
| 2 | 55.5 | 5.2 | not given | 5 | 11.4616 | 10.0268 | 64.197379 |
| 3 | 102 | 5.84 | not given | 1.5 | 1.5 | 7.0365 | 106.908032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.6869 | 2 | 1.7725 / 49.66 | element 1 |
| 2 | 32.5903 | 3.441 | air |  |
| 3 | 62.2498 | 1.8 | 1.7725 / 49.66 | element 2 |
| 4 | 36.5648 | 0.15 | air |  |
| 5 | 28.6069 | 4.5 | 1.84666 / 23.78 | element 3 |
| 6 | 42.3759 | d6 | air |  |
| 7 | 263.655 | 1.9 | 1.60311 / 60.7 | element 4 |
| 8 | 33.463 | 1.495 | air |  |
| 9 | 34.3196 | 3 | 1.5927 / 35.29 | element 5 |
| 10 | 125.3712 | d10 | air |  |
| 11 | 336.054 | 2.8 | 1.60311 / 60.7 | element 6 |
| 12 | -97.4767 | 0.15 | air |  |
| 13 | 25.2075 | 4.7 | 1.6968 / 55.52 | element 7 |
| 14 | -242.233 | 1 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 39.905 | 4.7 | 1.60311 / 60.7 | element 8 |
| 17 | -74.7879 | 1.5 | 1.80518 / 25.43 | element 9 |
| 18 | 37.2953 | 2.7 | air |  |
| 19 | -34.7291 | 1.4 | 1.801 / 34.97 | element 10 |
| 20 | 108.1482 | d20 | air |  |
| 21 | 52.7817 | 6 | 1.5927 / 35.29 | element 11 |
| 22 | -40.4082 | 0.15 | air | asphere |
| 23 | -77.9807 | 1.6 | 1.8061 / 40.95 | element 12 |
| 24 | -198.0398 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | 1.4317E-05 | 6.3138E-08 | -5.8018E-10 | 3.6692E-12 | -8.2702E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 55.5 | mm | 0.222 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.195 | mm | 0.257 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 106.901 | mm | 0.428 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
