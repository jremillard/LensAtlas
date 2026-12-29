# Zoom lens, 9 elements, 3.65 to 29.2 mm, f/1.8 to 2.9

- lens: US5418646A/embodiment-2
- source: US5418646A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 29.2
- f_number: 1.8 to 2.9
- half_field_deg: 33.8 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
varifocal ratio". It has 9 elements and 3 aspheric surfaces. The focal length is 3.65 to 29.2 mm at
f/1.8 to 2.9, with a half field of 33.8 to 2.3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.65 | 1.8 | 33.8 | 0.5 | 14.282 | 6.67 | 1.579 | 1.864 | 0.999824 |
| 2 | 10.32 | 2.1 | not given | 9.276 | 5.506 | 5.155 | 1.177 | 3.78 | 1.00045 |
| 3 | 29.2 | 2.9 | 2.3 | 13.782 | 1 | 1 | 2.339 | 6.773 | 1.000555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.2988 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 20.4603 | 4.0845 | 1.60311 / 60.7 | element 2 |
| 3 | 6546.0829 | 0.15 | air |  |
| 4 | 18.8069 | 2.4325 | 1.56384 / 60.69 | element 3 |
| 5 | 52.0984 | d5 | air |  |
| 6 | 52.4371 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 4.8877 | 3.3502 | air |  |
| 8 | -24.3828 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 8.9707 | 2.1 | 1.80518 / 25.43 | element 6 |
| 10 | 29.1234 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 5.591 | 3.5 | 1.6691 / 55.4 | element 7, asphere |
| 13 | -12.4801 | 0.15 | air | asphere |
| 14 | 34.8847 | 0.7464 | 1.80518 / 25.43 | element 8 |
| 15 | 5.0104 | d15 | air |  |
| 16 | 10.3129 | 1.7 | 1.56384 / 60.69 | element 9 |
| 17 | -39.148 | d17 | air |  |
| 18 | infinity | 4.5 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 1 | 1.48749 / 70.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.7972E-04 | 4.2085E-06 | -3.7506E-07 |
| 12 | 0 | -6.2959E-04 | -8.9037E-06 | 1.1052E-08 |
| 13 | 0 | 8.2473E-04 | -1.4364E-05 | 8.2645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.32 | mm | 0.0413 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 29.2 | mm | 0.117 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
