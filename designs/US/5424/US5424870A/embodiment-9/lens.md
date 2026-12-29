# Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2

- lens: US5424870A/embodiment-9
- source: US5424870A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 80
- f_number: 3.4 to 6.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 8 aspheric surfaces. The focal length is 36.2 to 80 mm at f/3.4 to 6.2. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.4 | not given | 2.6 | 12.038 | 8.308836 |
| 2 | 55 | 4.5 | not given | 7.282 | 5.508 | 22.537791 |
| 3 | 80 | 6.2 | not given | 9.711 | 1.111 | 41.939089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.134 | 1.5 | 1.76182 / 26.55 | element 1, asphere |
| 2 | 29.954 | 1 | air | asphere |
| 3 | 16.655 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | -415.982 | d4 | air | asphere |
| 5 | -61.836 | 1.093 | 1.801 / 46.54 | element 3, asphere |
| 6 | 18.314 | 1.539 | air |  |
| 7 | 47.492 | 3.492 | 1.71736 / 29.42 | element 4 |
| 8 | -19.669 | 3.795 | air | asphere |
| 9 | 54.224 | 1.695 | 1.7985 / 22.6 | element 5 |
| 10 | 17.656 | 1.492 | air | asphere |
| 11 | 36.784 | 3.974 | 1.51728 / 69.68 | element 6 |
| 12 | -13.659 | 0 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -22.287 | 2.699 | 1.70055 / 30.11 | element 7, asphere |
| 15 | -17.077 | 3.418 | air |  |
| 16 | -12.256 | 1.799 | 1.67 / 57.07 | element 8, asphere |
| 17 | -181.256 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.69863 | -8.4652E-06 | 7.667E-08 | -1.9173E-10 | -7.4575E-11 | 2.7418E-13 |
| 2 | -2.2553 | 1.3095E-06 | 5.3216E-08 | 1.8505E-10 | -7.4575E-11 | 2.7418E-13 |
| 4 | -0.00328 | 1.6742E-05 | -6.1345E-08 | -1.0736E-10 | -7.4575E-11 | 2.7418E-13 |
| 5 | 0.2553 | -7.3465E-05 | 2.2796E-07 | 3.5112E-10 | -7.4575E-11 | 2.7418E-13 |
| 8 | 5.2363 | 1.1247E-04 | 3.7573E-07 | 2.8943E-08 | -7.4575E-11 | 2.7418E-13 |
| 10 | -3.4562 | 2.4416E-05 | -8.958E-08 | -8.0088E-10 | -7.4575E-11 | 2.7418E-13 |
| 14 | 0 | 1.4089E-05 | -2.1346E-07 | 7.0425E-09 | -7.4575E-11 | 2.7418E-13 |
| 16 | -0.41264 | 6.6498E-06 | -9.6584E-09 | 1.3853E-10 | -7.4575E-11 | 2.7418E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
