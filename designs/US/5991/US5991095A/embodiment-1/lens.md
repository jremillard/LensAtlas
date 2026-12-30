# Zoom lens, 5 elements, 23.9 to 48.4 mm, f/5.9 to 9.2

- lens: US5991095A/embodiment-1
- source: US5991095A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.9 to 48.4
- f_number: 5.9 to 9.2
- half_field_deg: 36 to 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact two-group zoom lens". It has 5
elements and 4 aspheric surfaces. The focal length is 23.9 to 48.4 mm at f/5.9 to 9.2, with a half
field of 36 to 19.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 23.9 | 5.9 | 36 | 7.61 | 7.838929 |
| 2 | 48.4 | 9.2 | 19.7 | 3.7 | 29.975463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.555 | 0.9 | 1.84665 / 23.9 | element 1 |
| 2 | -25.721 | 1.49 | air |  |
| 3 | 120 | 1.2 | 1.49023 / 57.5 | element 2, asphere |
| 4 | 1000 | 1.04 | air | asphere |
| 5 | 26.099 | 3.4 | 1.48749 / 70.4 | element 3 |
| 6 | -7.445 | d6 | air |  |
| 7 | -20.416 | 2.23 | 1.49023 / 57.5 | element 4, asphere |
| 8 | -11.676 | 2.1 | air | asphere |
| 9 | -5.944 | 1 | 1.72916 / 54.8 | element 5 |
| 10 | -31.455 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.525426 | -6.822857E-04 | -3.84737E-06 | -4.289756E-07 | 5.508285E-10 |
| 4 | -0.2812211 | 4.509014E-06 | 7.016549E-06 | 7.834742E-08 | -2.461998E-10 |
| 7 | -24.61019 | -2.22226E-04 | 3.644828E-05 | -1.2515E-06 | 2.30473E-08 |
| 8 | -10.376626 | -9.912453E-04 | 3.500264E-05 | -1.037293E-06 | 9.313598E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.9 | mm | 0.0956 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
