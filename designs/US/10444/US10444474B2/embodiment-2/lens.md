# Wide-angle lens, 9 elements, 6.376 mm, f/1.2

- lens: US10444474B2/embodiment-2
- source: US10444474B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.376
- f_number: 1.2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 9 elements and 16 aspheric surfaces. The focal length is 6.376 mm at
f/1.2, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5135 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0002 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1158.176318 | 6.332 | 1.565 / 58 | element 1, asphere |
| 2 | 7.617712959 | 19.118 | air | asphere |
| 3 | 13.37024126 | 6.256 | 1.565 / 54.5 | element 2, asphere |
| 4 | -13.69509741 | -0.632 | air | asphere |
| 5 | infinity | 1.027 | air |  |
| 6 | 15.5909139 | 3.306 | 1.565 / 58 | element 3, asphere |
| 7 | 36.12772478 | 1.367 | air | asphere |
| 8 | -10.15029831 | 0.566 | 1.661 / 20.4 | element 4, asphere |
| 9 | 69.91832335 | 0.353 | air | asphere |
| 10 | -14.71547398 | 0.91 | 1.565 / 58 | element 5, asphere |
| 11 | -8.379458163 | 0.05 | air | asphere |
| 12 | 136.4586744 | 0.774 | 1.661 / 20.4 | element 6, asphere |
| 13 | 17.86369798 | 0.05 | air | asphere |
| 14 | 6.433934702 | 3.051 | 1.565 / 58 | element 7, asphere |
| 15 | 18.12431707 | 1.627 | air | asphere |
| 16 | 30.67967561 | 0.525 | 1.661 / 20.4 | element 8, asphere |
| 17 | 39.61629946 | 1.5 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 | element 9 |
| 19 | infinity | 3.625 | air |  |
| 20 | infinity | -0.008 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 50 | 8.745338E-06 | -3.776418E-08 | 9.650521E-11 | -8.234251E-14 |
| 2 | -0.4007026 | 4.480147E-05 | -1.721456E-08 | 4.17081E-09 | -9.46055E-11 |
| 3 | -0.3689479 | -7.353891E-05 | -1.054626E-06 | -1.640488E-08 | -8.438237E-11 |
| 4 | 0.5210603 | 2.637359E-04 | -3.804444E-06 | 3.077317E-08 | -1.539478E-10 |
| 6 | 0.0355924 | -1.821115E-04 | 8.96953E-07 | -2.359672E-08 | 1.403294E-09 |
| 7 | -7.591468 | -8.465862E-04 | 9.176486E-06 | -4.634651E-08 | 6.216642E-10 |
| 8 | 0.03573161 | 6.983037E-04 | -1.260809E-05 | 1.372702E-07 | 2.00886E-10 |
| 9 | -41.04538 | -6.559872E-04 | 2.037929E-06 | 2.811369E-08 | 7.477176E-10 |
| 10 | -50 | -1.243135E-04 | 3.920058E-06 | 1.4852E-07 | 2.015974E-09 |
| 11 | -4.604627 | 3.982165E-04 | -2.778222E-06 | 1.185545E-07 | 4.349302E-09 |
| 12 | -50 | -5.218646E-04 | -5.099145E-06 | 1.929204E-07 | -5.270665E-09 |
| 13 | -49.91656 | 3.107251E-04 | 8.339285E-06 | -1.937994E-07 | -3.252633E-09 |
| 14 | -7.206758 | 4.497917E-04 | -1.374238E-05 | 1.340484E-07 | 3.920312E-09 |
| 15 | -7.069013 | -1.065016E-03 | 2.020802E-05 | -9.454363E-07 | 1.946195E-08 |
| 16 | -50 | -5.344279E-04 | -8.414056E-06 | 2.234396E-08 | -1.657816E-09 |
| 17 | 6.618714 | 2.287351E-05 | -3.150623E-07 | 5.208044E-07 | -6.182816E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3764 | mm | 0.0255 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number was added in the second check from the text of the patent.
