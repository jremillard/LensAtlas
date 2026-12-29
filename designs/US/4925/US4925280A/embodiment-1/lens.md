# Zoom lens, 8 elements, 9 to 54 mm, f/2.8

- lens: US4925280A/embodiment-1
- source: US4925280A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | not given | 3 | 36.286 | 4.117 | 16.053619 |
| 2 | 22 | 2.8 | not given | 21.518 | 17.767 | 2.224 | 17.946696 |
| 3 | 54 | 2.8 | not given | 38.322 | 0.963 | 6.134 | 14.036974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.1072 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 44.1086 | 8.4998 | 1.56965 / 49.33 | element 2 |
| 3 | -122.6307 | 0.1419 | air |  |
| 4 | 31.8845 | 3.9995 | 1.6935 / 53.23 | element 3 |
| 5 | 56.2973 | d5 | air |  |
| 6 | -26.7372 | 0.6877 | 1.883 / 40.78 | element 4 |
| 7 | 15.6181 | 8.0922 | air | asphere |
| 8 | -31.0794 | 1.4993 | 1.84666 / 23.78 | element 5 |
| 9 | -19.4162 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 8.7754 | 7.1794 | 1.7495 / 35.27 | element 6 |
| 12 | -51.2152 | 0.4472 | air |  |
| 13 | -22.9857 | 0.5 | 1.84666 / 23.78 | element 7 |
| 14 | 7.0609 | 0.3918 | air |  |
| 15 | 7.4864 | 2.1077 | 1.60311 / 60.7 | element 8 |
| 16 | -91.9629 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -9.44E-05 | 3.4884E-07 | -6.0372E-09 |
| 16 | 0 | 4.8452E-04 | 9.4968E-06 | 1.0157E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The space behind the last surface, D4: 3.653, 5.547 and 1.637.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a space D4 behind the last lens, but not what follows it. The paraxial image
  lies 12.401 behind the end of D4 at every position. Filters or prisms, which the text mentions,
  probably stand there.
