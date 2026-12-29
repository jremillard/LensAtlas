# Zoom lens, 6 elements, 39.3 to 101.3 mm, f/4.66 to 9.21

- lens: US5646787A/embodiment-3
- source: US5646787A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 101.3
- f_number: 4.66 to 9.21
- half_field_deg: 28.1 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.3 to 101.3 mm at f/4.66 to 9.21, with a half field of 28.1
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.66 | 28.1 | 15.8037 | 7.802038 |
| 2 | 63.1 | 6.55 | 18.65 | 7.7314 | 29.886924 |
| 3 | 101.3 | 9.21 | 12 | 2.7 | 65.396298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.216 | 2 | 1.49271 / 57.66 | element 1, asphere |
| 2 | 26.6873 | 3.723 | air |  |
| 3 | 591.4598 | 1.5 | 1.80518 / 25.43 | element 2 |
| 4 | 30.0723 | 8.542 | 1.61484 / 51.17 | element 3 |
| 5 | -16.2005 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -39.2669 | 0.1 | 1.5254 / 51.81 | element 4, asphere |
| 8 | -90.5659 | 3.2 | 1.58144 / 40.75 | element 5 |
| 9 | -24.1773 | 4.635 | air |  |
| 10 | -11.0715 | 1.5 | 1.72916 / 54.68 | element 6 |
| 11 | -41.6818 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.9793 | -7.7289E-05 | -5.175E-07 | -1.8953E-09 | 6.062E-11 | -9.2184E-13 |
| 7 | 2.359 | 6.1437E-05 | 4.2736E-07 | -3.8212E-09 | 9.7732E-11 | -5.7392E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.89 | mm | 0.12 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.4 | mm | 0.262 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
