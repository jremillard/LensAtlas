# Zoom lens, 4 elements, 39.1 to 102.1 mm, f/3.6 to 9.4

- lens: US5659428A/embodiment-1
- source: US5659428A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 102.1
- f_number: 3.6 to 9.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 4 elements and 4 aspheric
surfaces. The focal length is 39.1 to 102.1 mm at f/3.6 to 9.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | not given | 16.559 | 8.8159 |
| 2 | 55 | 5.1 | not given | 10.81 | 23.28702 |
| 3 | 102.1 | 9.4 | not given | 4.275 | 66.219487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.261 | 2.5 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 21.818 | 4.4 | air | asphere |
| 3 | 128.904 | 4.9 | 1.58913 / 61.25 | element 2 |
| 4 | -14.59 | d4 | air |  |
| 5 | -67.105 | 3.3 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -34.388 | 4.88 | air | asphere |
| 7 | -11.956 | 1 | 1.781 / 44.55 | element 4 |
| 8 | -44.532 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.6966E-04 | 0 | -7.9936E-07 | 0 | 2.9138E-09 | 0 |
| 2 | 0 | 0 | -1.3003E-04 | 0 | -8.5242E-07 | 0 | 2.7253E-08 | 0 |
| 5 | 0 | -3.7891E-04 | 2.4109E-04 | -4.1114E-05 | 4.5938E-06 | 8.7306E-08 | -4.4434E-08 | -4.2186E-10 |
| 6 | 0 | -3.6195E-04 | 1.3866E-04 | -1.2138E-05 | -2.9489E-07 | 3.9458E-08 | 4.4473E-08 | -6.4254E-09 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 7.7E-11 | 0 | -1.4876E-12 | 0 |
| 2 | -2.1163E-10 | 0 | -1.3969E-12 | 0 |
| 5 | 3.4225E-10 | 8.2545E-12 | -1.8935E-12 | 7.4972E-16 |
| 6 | 1.0949E-10 | 2.5726E-11 | -1.7438E-12 | 6.8692E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.1 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints A14 = -0.65974E-18 and A16 = -0.10790E-19 below the terms of surfaces 1 and
  2, and A14 = 0.58928E-15, A15 = 0.90229E-16 and A16 = 0.10125E-16 below the terms of surfaces 5
  and 6. The text does not show to which of the two surfaces they belong, so they are missing here.
  They are very small.
