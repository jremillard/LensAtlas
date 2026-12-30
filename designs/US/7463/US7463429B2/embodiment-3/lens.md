# Zoom lens, 8 elements, 2.67 to 5.76 mm, f/1.4

- lens: US7463429B2/embodiment-3
- source: US7463429B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.67 to 5.76
- f_number: 1.4
- half_field_deg: 36.8 to 19.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical apparatus". It has 8 elements and one
aspheric surface. The focal length is 2.67 to 5.76 mm at f/1.4, with a half field of 36.8 to 19.15
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.67 | 1.4 | 36.8 | 23.32 | 5.68 | 2 | 2.825342 |
| 2 | 4.21 | 1.4 | 25.4 | 9.69 | 3.84 | 3.84 | 2.822537 |
| 3 | 5.76 | 1.4 | 19.15 | 4.37 | 2 | 5.68 | 2.819862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.78209 | 0.9 | 1.64 / 60.2 | element 1 |
| 2 | 8.26867 | 5.4 | air |  |
| 3 | -30.2248 | 0.9 | 1.64 / 60.2 | element 2 |
| 4 | 10.33476 | 1.4 | air |  |
| 5 | 12.85371 | 2.2 | 1.84666 / 23.8 | element 3 |
| 6 | 24.84249 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 38.83714 | 1.7 | 1.7859 / 43.9 | element 4, asphere |
| 9 | -21.0782 | 0.1 | air |  |
| 10 | 9.03651 | 2.5 | 1.6968 / 55.5 | element 5 |
| 11 | 19.64571 | 1.26 | air |  |
| 12 | -17.6397 | 1.8 | 1.80518 / 25.5 | element 6 |
| 13 | 8.85416 | 1.2 | air |  |
| 14 | 60 | 2.2 | 1.6968 / 55.5 | element 7 |
| 15 | -12.5 | 0.8 | air |  |
| 16 | 13.75 | 4.2 | 1.5168 / 64.2 | element 8 |
| 17 | -11.2 | d17 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.77216 | -5.64997E-06 | 2.47083E-10 | 3.34484E-19 | 1.80763E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.67 | mm | 0.0107 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.21 | mm | 0.0168 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 5.76 | mm | 0.023 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
