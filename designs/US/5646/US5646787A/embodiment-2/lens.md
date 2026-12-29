# Zoom lens, 6 elements, 39.3 to 101.3 mm, f/4.66 to 9.21

- lens: US5646787A/embodiment-2
- source: US5646787A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 101.3
- f_number: 4.66 to 9.21
- half_field_deg: 28.25 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.3 to 101.3 mm at f/4.66 to 9.21, with a half field of
28.25 to 12 degrees. The table gives 3 positions.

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
| 1 | 39.3 | 4.66 | 28.25 | 16.5148 | 8.326163 |
| 2 | 63.1 | 6.55 | 18.85 | 8.0084 | 31.678869 |
| 3 | 101.3 | 9.21 | 12 | 2.7 | 69.381118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9651 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 13.7522 | 5.639 | air |  |
| 3 | 68.1636 | 1.5 | 1.80518 / 25.43 | element 2 |
| 4 | 29.1814 | 8.64 | 1.56873 / 63.16 | element 3 |
| 5 | -15.2156 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -36.5042 | 0.1 | 1.5254 / 51.81 | element 4, asphere |
| 8 | -88.447 | 3.2 | 1.59551 / 39.21 | element 5 |
| 9 | -24.2822 | 5.139 | air |  |
| 10 | -11.591 | 1.5 | 1.72916 / 54.68 | element 6 |
| 11 | -42.5958 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1436 | -6.5896E-05 | -4.0766E-07 | -2.8637E-09 | -4.6728E-12 | 3.1597E-13 |
| 7 | 3.3297 | 5.7785E-05 | 5.1396E-07 | 4.0435E-10 | 2.0221E-11 | -1.4738E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.33 | mm | 0.0333 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.68 | mm | 0.127 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.39 | mm | 0.278 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
