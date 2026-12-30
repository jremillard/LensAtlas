# Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2

- lens: US5872659A/embodiment-2
- source: US5872659A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements and 5
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.6 to 7.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 1.909 | 20.469 | 4.635 | 4.821 | 20.995363 |
| 2 | 70 | 6.2 | not given | 22.988 | 9.308 | 0.437 | 4.277 | 44.17758 |
| 3 | 215 | 7.2 | not given | 40.004 | 0.7 | 0.3 | 2.437 | 69.219311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.195 | 0.963 | 1.8335 / 21 | element 1 |
| 2 | 56.074 | 9.333 | 1.4931 / 83.58 | element 2 |
| 3 | -672.875 | 0.1 | air |  |
| 4 | 46.724 | 4.952 | 1.4931 / 83.58 | element 3 |
| 5 | 119.226 | d5 | air |  |
| 6 | 53.326 | 0.8 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 13.825 | 5.62 | air |  |
| 8 | -39.384 | 0.8 | 1.7725 / 49.77 | element 5 |
| 9 | 143.656 | 0.1 | air |  |
| 10 | 22.73 | 2.585 | 1.8335 / 21 | element 6 |
| 11 | 537.042 | 1.624 | air |  |
| 12 | -24.193 | 0.8 | 1.7545 / 51.57 | element 7 |
| 13 | 177.826 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 12.696 | 4.437 | 1.48749 / 70.44 | element 8 |
| 16 | -37.895 | 0.1 | air |  |
| 17 | 15.832 | 3.241 | 1.48749 / 70.44 | element 9 |
| 18 | 42.152 | 1.51 | air |  |
| 19 | -22.724 | 4.075 | 1.834 / 37.05 | element 10, asphere |
| 20 | 53.768 | d20 | air | asphere |
| 21 | 25.99 | 3.287 | 1.48749 / 70.44 | element 11 |
| 22 | -18.367 | 4.942 | 1.8335 / 21 | element 12 |
| 23 | -26.858 | d23 | air |  |
| 24 | -30.4 | 1.522 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -20.74 | 0.689 | air | asphere |
| 26 | -14.377 | 0.8 | 1.7545 / 51.57 | element 14 |
| 27 | -32.16 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.9518E-06 | 6.1148E-08 | -9.4297E-10 | 5.6977E-12 | -1.1047E-14 |
| 19 | 0 | -3.0247E-05 | 2.2246E-07 | 2.2992E-10 | -1.4383E-11 | -4.6278E-13 |
| 20 | 0 | 5.5261E-05 | 4.348E-07 | 1.078E-09 | 4.0777E-11 | 1.7109E-12 |
| 24 | 0 | -5.2233E-05 | -6.0716E-07 | -5.5163E-09 | 4.4153E-11 | -7.2659E-14 |
| 25 | 0 | -3.025E-05 | -5.4183E-07 | -4.2016E-10 | -4.4615E-11 | 3.72E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the third lens unit begins with the aperture. That is the plane surface 14 of
  the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
