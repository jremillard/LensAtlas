# Zoom lens, 12 elements, 6.33 to 17.89 mm, f/3.57 to 3.75

- lens: US7068429B1/embodiment-5
- source: US7068429B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.33 to 17.89
- f_number: 3.57 to 3.75
- half_field_deg: 31.3 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 12 elements and 4 aspheric
surfaces. The focal length is 6.33 to 17.89 mm at f/3.57 to 3.75, with a half field of 31.3 to 10.8
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 6.33 | 3.57 | 31.3 | 1 | 12.67 | 1.5 | -0.025307 |
| 2 | 17.89 | 3.75 | 10.8 | 8.59 | 2.07 | 4.52 | -0.043182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -142.7206 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 15 | 2.73 | air |  |
| 3 | infinity | 9.5 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 50.7492 | 3.25 | 1.62041 / 60.3 | element 2 |
| 6 | -19.0891 | 0.1 | air |  |
| 7 | 19.802 | 2.6 | 1.72916 / 54.7 | element 3 |
| 8 | -200.0468 | d8 | air |  |
| 9 | -35.0024 | 0.6 | 1.883 / 40.8 | element 4 |
| 10 | 9.1703 | 1.2 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 9.0446 | 1.81 | 1.84666 / 23.8 | element 6 |
| 13 | 290.6786 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 7.0645 | 1.75 | 1.68893 / 31.1 | element 7, asphere |
| 16 | -36.764 | 2 | air | asphere |
| 17 | 8.6263 | 2.14 | 1.5168 / 64.2 | element 8 |
| 18 | -11.9525 | 0.6 | 1.92286 / 18.9 | element 9 |
| 19 | 5.161 | d19 | air |  |
| 20 | 8.7388 | 0.6 | 1.92286 / 18.9 | element 10 |
| 21 | 7.2544 | 2.51 | 1.51823 / 59 | element 11 |
| 22 | -83.3725 | 0.87 | air |  |
| 23 | -11.7244 | 1.53 | 1.56865 / 58.6 | element 12, asphere |
| 24 | -7.2262 | 7.04 | air | asphere |
| 25 | infinity | 1 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.4701421 | -9.4696061E-06 | 7.7149278E-07 | 5.374223E-07 | -4.401071E-09 |
| 16 | 0.0000633000000001 | 1.5265145E-04 | 1.9396765E-06 | 3.0743834E-07 | 1.1636543E-08 |
| 23 | 0.107337 | -6.687598E-04 | 4.1585122E-06 | 8.9884313E-09 | 9.1306481E-09 |
| 24 | -0.2595478 | -6.9988517E-05 | -1.9798874E-06 | 7.4423487E-07 | -1.9944328E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 17.89 | mm | 0.0716 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
