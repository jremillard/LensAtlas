# Zoom lens, 19 elements, 45.6 mm, f/4.7

- lens: US7453642B2/embodiment-3
- source: US7453642B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.6
- f_number: 4.7
- half_field_deg: 6.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 19 elements and 3 aspheric surfaces. The focal length is 45.6 mm at f/4.7,
with a half field of 6.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.745 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.164 | 2.38 | 1.48749 / 70.23 | element 1 |
| 2 | 151.636 | 0.09 | air |  |
| 3 | 45.567 | 1.39 | 1.7495 / 35.33 | element 2 |
| 4 | 27.997 | 6.38 | 1.51633 / 64.14 | element 3, asphere |
| 5 | 32265.515 | 0.81 | air |  |
| 6 | 563.103 | 0.63 | 1.75047 / 52.57 | element 4 |
| 7 | 53.263 | 0.94 | air |  |
| 8 | 73.823 | 0.69 | 1.86091 / 37.91 | element 5 |
| 9 | 29.252 | 1.21 | air |  |
| 10 | -34.667 | 0.69 | 1.62227 / 60.15 | element 6 |
| 11 | 38.419 | 0.08 | air |  |
| 12 | 37.788 | 2.04 | 1.84666 / 23.93 | element 7 |
| 13 | 1217.756 | 4.4 | air |  |
| 14 | 19.63 | 0.69 | 1.85751 / 34.13 | element 8 |
| 15 | 13.291 | 3.32 | 1.58313 / 59.4 | element 9 |
| 16 | -61.57 | 0.63 | air | asphere |
| 17 | infinity | 2.1 | air | stop |
| 18 | -15.425 | 1.2 | 1.7343 / 53.41 | element 10 |
| 19 | 26.979 | 1.67 | 1.84666 / 23.93 | element 11 |
| 20 | -186.019 | 5.75 | air |  |
| 21 | 63.786 | 2.81 | 1.58313 / 59.4 | element 12 |
| 22 | -29.717 | 0.09 | air | asphere |
| 23 | 494.358 | 0.69 | 1.84666 / 23.93 | element 13 |
| 24 | 19.29 | 3.2 | 1.48749 / 70.23 | element 14 |
| 25 | -31.616 | 0.09 | air |  |
| 26 | 25.367 | 2.28 | 1.77368 / 50.08 | element 15 |
| 27 | -96.489 | 9.68 | air |  |
| 28 | 170.237 | 0.69 | 1.74571 / 52.81 | element 16 |
| 29 | 17.629 | 1.26 | air |  |
| 30 | 130.661 | 2.81 | 1.6353 / 35.11 | element 17 |
| 31 | -15.482 | 0.69 | 1.83481 / 42.72 | element 18 |
| 32 | 39.656 | 1.76 | air |  |
| 33 | 37.95 | 2.11 | 1.84666 / 23.78 | element 19 |
| 34 | 141.617 | 24.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 4 | 0 | -4.8181E-05 | 4.283E-09 | -2.9069E-12 | 0 |
| 16 | 0 | 0 | -3.451E-06 | 1.278E-08 | -9.416E-10 |
| 22 | 0 | 0 | 1.206E-05 | -3.63E-08 | 2.726E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.6 | mm | 0.182 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13, 17, 20, 27, 32 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
