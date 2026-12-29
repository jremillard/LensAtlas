# Zoom lens, 7 elements, 9 to 54 mm, f/2.8

- lens: US4925280A/embodiment-5
- source: US4925280A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | not given | 2.911 | 27.594 | 11.966 | 25.282843 |
| 2 | 22 | 2.8 | not given | 19.091 | 11.414 | 12.297 | 24.951753 |
| 3 | 54 | 2.8 | not given | 29.985 | 0.52 | 18.219 | 19.030534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.5525 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 28.7173 | 8.4996 | 1.60729 / 49.19 | element 2 |
| 3 | -614.9359 | 0.1348 | air |  |
| 4 | 31.7354 | 4.6994 | 1.70154 / 41.24 | element 3 |
| 5 | 230.7893 | d5 | air |  |
| 6 | -17.5438 | 0.9 | 1.883 / 40.78 | element 4 |
| 7 | 11.2089 | 3.594 | air | asphere |
| 8 | -35.3635 | 2.5 | 1.84666 / 23.78 | element 5 |
| 9 | -12.99 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -15.3941 | 0.7 | 1.84666 / 23.78 | element 6, asphere |
| 12 | -63.4565 | 0.5694 | air |  |
| 13 | 15.6213 | 5.6 | 1.60311 / 60.7 | element 7 |
| 14 | -11.8455 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.0124E-04 | -2.1154E-06 | 1.4744E-08 |
| 11 | 0 | -8.1624E-05 | 5.1417E-07 | 5.1314E-08 |
| 14 | 0 | 1.3396E-04 | 2.507E-06 | -7.6125E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- The space behind the last surface, D4: 12.882, 12.551 and 6.630.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a space D4 behind the last lens, but not what follows it. The paraxial image
  lies 12.401 behind the end of D4 at every position. Filters or prisms, which the text mentions,
  probably stand there.
