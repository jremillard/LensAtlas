# Zoom lens, 6 elements, 10 to 40 mm, f/2.8

- lens: US4925280A/embodiment-9
- source: US4925280A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 40
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 10 to 40 mm at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.8 | not given | 3.25 | 40.502 | 14.441 | 26.881003 |
| 2 | 20 | 2.8 | not given | 21.685 | 22.068 | 13.446 | 27.875207 |
| 3 | 40 | 2.8 | not given | 36.268 | 7.485 | 14.81 | 26.511859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.4376 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 24.648 | 1.9318 | air |  |
| 3 | 26.3554 | 9.3025 | 1.60729 / 49.19 | element 2 |
| 4 | -139.1914 | d4 | air |  |
| 5 | -20.4821 | 0.9998 | 1.883 / 40.78 | element 3 |
| 6 | 17.3498 | 5.0011 | air | asphere |
| 7 | -32.6825 | 2.5008 | 1.84666 / 23.78 | element 4, asphere |
| 8 | -15.9197 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 34.7816 | 1.0002 | 1.84666 / 23.78 | element 5 |
| 11 | 16.4372 | 0.5685 | air |  |
| 12 | 11.4422 | 9.6044 | 1.60311 / 60.7 | element 6 |
| 13 | -32.5904 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.093E-04 | 9.9836E-07 | -1.1537E-08 |
| 7 | 0 | -1.4236E-05 | 5.9404E-07 | -5.6849E-09 |
| 13 | 0 | 1.1895E-04 | -1.4005E-07 | 3.068E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- The space behind the last surface, D4: 14.480, 15.475 and 14.111.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a space D4 behind the last lens, but not what follows it. The paraxial image
  lies 12.401 behind the end of D4 at every position. Filters or prisms, which the text mentions,
  probably stand there.
