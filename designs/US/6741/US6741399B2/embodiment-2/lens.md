# Zoom lens, 10 elements, 5.2 to 38.39 mm, f/2.9 to 3.2

- lens: US6741399B2/embodiment-2
- source: US6741399B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 38.39
- f_number: 2.9 to 3.2
- half_field_deg: 28.65 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Four-group zoom lens". It has 10
elements and 4 aspheric surfaces. The focal length is 5.2 to 38.39 mm at f/2.9 to 3.2, with a half
field of 28.65 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.9 | 28.65 | 1 | 17.552 | 6.538 | 18.485 | -7.998623 |
| 2 | 14.15 | not given | not given | 9.816 | 8.737 | 3.446 | 13.577 | 0.000861 |
| 3 | 38.39 | 3.2 | 4.25 | 16.265 | 2.287 | 3.608 | 13.416 | 0.001574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.1449 | 0.95 | 1.84666 / 23.8 | element 1 |
| 2 | 21.6922 | 4.43 | 1.48749 / 70.2 | element 2 |
| 3 | -118.7829 | 0.1 | air |  |
| 4 | 21.7934 | 2.96 | 1.83481 / 42.7 | element 3 |
| 5 | 117.1507 | d5 | air |  |
| 6 | -158.217 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 5.969 | 2.20175 | air |  |
| 8 | -17.2038 | 0.71 | 1.51742 / 52.4 | element 5 |
| 9 | 6.7018 | 2.5 | 1.84666 / 23.8 | element 6 |
| 10 | 36.2107 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 13.3022 | 1.35 | 1.50869 / 56 | element 7, asphere |
| 13 | infinity | d13 | air | asphere |
| 14 | 8.3216 | 1.25 | 1.84666 / 23.8 | element 8 |
| 15 | 4.9922 | 2.7 | 1.48749 / 70.2 | element 9 |
| 16 | -93.6505 | 2 | air |  |
| 17 | 17.8569 | 1.48 | 1.50869 / 56 | element 10, asphere |
| 18 | 96.7902 | d18 | air | asphere |
| 19 | infinity | 1.05 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.2016586457 | 2.285233617E-04 | -8.131216416E-05 | 5.630240565E-06 | -2.01957175E-07 |
| 13 | 0.000195613 | 3.194483082E-04 | -7.94629013E-05 | 5.23042626E-06 | -1.812197872E-07 |
| 17 | -0.3073216284 | 1.446991682E-03 | 1.206702688E-05 | 1.984995699E-06 | 8.814154965E-08 |
| 18 | -1.6025427553 | 1.746853975E-03 | 1.40510553E-05 | 1.877577002E-06 | 2.630426744E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 38.39 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space d18 at the wide-angle end, 18.485, is probably a misprint of 10.485: the image is then
  in the same place behind the last surface as at the other positions.
