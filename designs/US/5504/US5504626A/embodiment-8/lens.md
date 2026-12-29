# Zoom lens, 10 elements, 29 to 106.1 mm, f/4.6 to 5.84

- lens: US5504626A/embodiment-8
- source: US5504626A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 106.1
- f_number: 4.6 to 5.84
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
vari-focal ratio". It has 10 elements and 3 aspheric surfaces. The focal length is 29 to 106.1 mm at
f/4.6 to 5.84, with a half field of 35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.6 | 35 | 12.3789 | 39.8722 | 2 | 18.2567 | 38.500448 |
| 2 | 55.5 | 5.2 | not given | 5 | 14.7054 | 4.9906 | 9.4364 | 59.415191 |
| 3 | 106.1 | 5.84 | not given | 1.3 | 1.38 | 10.4578 | 1.8 | 87.480728 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -184.4995 | 2.3 | 1.603 / 65.48 | element 1 |
| 2 | 29.182 | 6.286 | air | asphere |
| 3 | 43.3451 | 4.108 | 1.7555 / 25.07 | element 2 |
| 4 | 87.446 | d4 | air |  |
| 5 | 343.536 | 1.9 | 1.497 / 81.61 | element 3 |
| 6 | 42.7268 | d6 | air |  |
| 7 | 46.2403 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | 22.9759 | 5.6 | 1.72916 / 54.68 | element 5 |
| 9 | -123.2525 | 0.15 | air |  |
| 10 | 23.458 | 4.73 | 1.497 / 81.61 | element 6 |
| 11 | 29807.5862 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | -143.8893 | 3.5 | 1.80518 / 25.43 | element 7 |
| 14 | -19.5966 | 1.4 | 1.79952 / 42.24 | element 8 |
| 15 | 37.1362 | d15 | air |  |
| 16 | 77.2187 | 4 | 1.53996 / 59.57 | element 9 |
| 17 | -38.0322 | 0.15 | air | asphere |
| 18 | -67.8566 | 1.6 | 1.80518 / 25.43 | element 10 |
| 19 | -2667.8957 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.0000026135 | -5.8787E-09 | -4.199E-12 | -1.3049E-15 |
| 17 | 0.000015037 | -9.2992E-10 | -3.8455E-11 | -7.3023E-13 |
| 19 | 0.00000072172 | 3.0418E-08 | 6.0296E-11 | 3.202E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 55.5 | mm | 0.222 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.415 | mm | 0.238 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 106.1 | mm | 0.424 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.481 | mm | 0.35 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
