# Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2

- lens: US5539582A/embodiment-11
- source: US5539582A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.8
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 36 to 101.8 mm at f/4.1 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 13.051 | 6 | 11.679 | 13.663296 |
| 2 | 60.6 | 6.1 | not given | 7.298 | 6 | 4.719 | 37.893432 |
| 3 | 101.8 | 8.2 | not given | 2.9 | 0 | 3.15 | 64.163589 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.94 | 1.63 | 1.713 / 53.93 | element 1 |
| 2 | 15.098 | 1.661 | air |  |
| 3 | 16.458 | 4.3 | 1.6398 / 34.55 | element 2 |
| 4 | 44.779 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 14.168 | 4.773 | 1.60311 / 60.74 | element 3, asphere |
| 7 | -839.292 | 0.578 | air | asphere |
| 8 | -218.384 | 4.183 | 1.84666 / 23.82 | element 4 |
| 9 | 14.847 | 0.5 | air |  |
| 10 | 21.438 | 3.633 | 1.6398 / 34.55 | element 5 |
| 11 | -23.38 | 1.69 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -69.203 | 3.65 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -17.995 | 2.45 | air |  |
| 15 | -11.66 | 1.5 | 1.713 / 53.93 | element 7 |
| 16 | -204.946 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.0838E-05 | 7.9022E-08 | -1.0651E-08 | 1.2956E-10 | -1.247E-12 |
| 7 | 0 | 3.0397E-06 | 7.9573E-08 | -7.5313E-09 | -6.4351E-12 | 2.0373E-13 |
| 13 | 0 | 4.3636E-05 | -5.6373E-08 | 8.2388E-09 | -9.5917E-11 | 5.3571E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
