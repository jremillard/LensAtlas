# Zoom lens, 11 elements, 50 to 34 mm, f/3

- lens: US6014267A/embodiment-3
- source: US6014267A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 34
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 11
elements and 2 aspheric surfaces. The focal length is 50 to 34 mm at f/3. The table gives 3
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 50 | 3 | not given | 2 | 33.022 | -0.001893 |
| 2 | 42 | 3 | not given | 12.189 | 17.761 | -0.001249 |
| 3 | 34 | 3 | not given | 27.172 | 2.5 | -0.000445 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1015.311 | 3.3 | 1.497 / 81.61 | element 1 |
| 2 | 26.219 | 7.3 | air |  |
| 3 | 52.039 | 4.8 | 1.493 / 58.34 | element 2, asphere |
| 4 | 58.172 | 23.6 | air |  |
| 5 | -25.661 | 7.3 | 1.62041 / 60.29 | element 3 |
| 6 | -28.598 | d6 | air |  |
| 7 | -394.784 | 3 | 1.80518 / 25.43 | element 4 |
| 8 | 92.939 | 8.8 | 1.67 / 57.07 | element 5 |
| 9 | -92.939 | 0.25 | air |  |
| 10 | 84.685 | 6.2 | 1.67 / 57.07 | element 6 |
| 11 | -318.235 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -103.621 | 2.7 | 1.7545 / 51.57 | element 7 |
| 14 | 99.08 | 5.5 | 1.80518 / 25.43 | element 8 |
| 15 | -228.118 | 50 | air |  |
| 16 | 496.828 | 3 | 1.84666 / 23.82 | element 9 |
| 17 | 53.346 | 4.5 | air |  |
| 18 | 97.515 | 5.5 | 1.493 / 58.34 | element 10 |
| 19 | -217.1 | 0.3 | air | asphere |
| 20 | 72.872 | 15 | 1.497 / 81.61 | element 11 |
| 21 | -47.509 | 35.529 | air |  |
| 22 | infinity | 35.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1 | 4.0645E-06 | -8.4472E-10 | 1.1082E-11 | -6.687E-15 |
| 19 | 0 | 2.252E-06 | 4.5221E-10 | -1.6144E-13 | 9.0748E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
