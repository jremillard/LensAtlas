# Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75

- lens: US6185049B1/embodiment-4
- source: US6185049B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.8
- f_number: 5.65 to 10.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.2 to 87.8 mm at f/5.65 to 10.75. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | not given | 1.3 | 9.45 | 5.388095 |
| 2 | 43.8 | 7.4 | not given | 6.99 | 4.35 | 19.199328 |
| 3 | 87.8 | 10.75 | not given | 11.06 | 0.755 | 47.391205 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.003 | 0.8 | 1.835026 / 23.53 | element 1 |
| 2 | -39.968 | 0.1 | air |  |
| 3 | 12.788 | 5.26 | 1.48749 / 70.44 | element 2 |
| 4 | 79.382 | d4 | air |  |
| 5 | infinity | 1.26 | air | stop |
| 6 | -7.08 | 0.8 | 1.487762 / 70.4 | element 3 |
| 7 | -11.83 | 0.2 | air |  |
| 8 | 35.353 | 4.03 | 1.48749 / 70.44 | element 4, asphere |
| 9 | -8.487 | d9 | air | asphere |
| 10 | -9.916 | 1 | 1.48749 / 70.44 | element 5, asphere |
| 11 | 25.022 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 5.38703E-05 | -9.65311E-06 | 1.79961E-06 | -8.73946E-08 | 1.38291E-09 |
| 9 | 0 | 4.28842E-04 | -1.45699E-05 | 9.76448E-07 | -2.18385E-08 | 2.73075E-10 |
| 10 | 0.3852 | 9.79508E-05 | -1.3413E-05 | 6.10524E-07 | -1.18911E-08 | 9.06836E-11 |
| 11 | 0 | -3.16318E-04 | 3.19688E-06 | -2.35818E-08 | 9.10956E-11 | -1.13535E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 87.8 | mm | 0.351 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A8. The table gives 1.79961E-08, and this file uses 1.79961E-06
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 20 times smaller, and over the field about 6 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
