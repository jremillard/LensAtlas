# Zoom lens, 6 elements, 24.84 to 77.3 mm, f/4.2 to 11.5

- lens: US6940657B2/embodiment-5
- source: US6940657B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.84 to 77.3
- f_number: 4.2 to 11.5
- half_field_deg: 40.9 to 15.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 24.84 to 77.3 mm at f/4.2 to 11.5, with a half field of 40.9 to 15.47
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 24.84 | 4.2 | 40.9 | 1 | 8.05 | 6.469633 |
| 2 | 43.79 | 7 | 25.9 | 5.3 | 3.72 | 21.500046 |
| 3 | 77.3 | 11.5 | 15.47 | 10.15 | 1 | 46.113313 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.288 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | -50.803 | 0.15 | air |  |
| 3 | 33.453 | 2.92 | 1.54814 / 45.79 | element 2 |
| 4 | -24.017 | d4 | air |  |
| 5 | infinity | 2.77 | air | stop |
| 6 | -12.351 | 3.93 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -11.388 | 0.15 | air | asphere |
| 8 | -23.141 | 3.71 | 1.53996 / 59.46 | element 4 |
| 9 | -9.103 | d9 | air |  |
| 10 | -152.371 | 2.3 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -105.603 | 3.52 | air | asphere |
| 12 | -12.239 | 1.5 | 1.8061 / 40.92 | element 6 |
| 13 | 396.97 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.9143 | -2.2273E-04 | -1.4559E-05 | 1.0733E-06 | -4.1774E-08 |
| 7 | -1.4349 | -2.3E-06 | -1.4931E-06 | 6.9312E-08 | -7.555E-10 |
| 10 | 0 | 1.2492E-06 | -1.476E-06 | 3.0688E-08 | -5.6794E-11 |
| 11 | 0 | -9.2618E-05 | -9.3913E-07 | 6.1653E-09 | 1.1771E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.84 | mm | 0.0994 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 43.79 | mm | 0.175 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
