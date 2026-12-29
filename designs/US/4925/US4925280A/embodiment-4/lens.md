# Zoom lens, 8 elements, 9 to 54 mm, f/2.8

- lens: US4925280A/embodiment-4
- source: US4925280A
- example: Embodiment 4, in text.md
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | not given | 3 | 31.742 | 11.535 | 24.411912 |
| 2 | 22 | 2.8 | not given | 21.459 | 13.283 | 9.814 | 26.133508 |
| 3 | 54 | 2.8 | not given | 33.97 | 0.772 | 13.114 | 22.833515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.4981 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 37.8965 | 8.4999 | 1.60311 / 60.7 | element 2 |
| 3 | -432.5984 | 0.1348 | air |  |
| 4 | 39.5629 | 4.5 | 1.70154 / 41.24 | element 3 |
| 5 | 302.2655 | d5 | air |  |
| 6 | -13.7728 | 0.8 | 1.883 / 40.78 | element 4, asphere |
| 7 | 17.8044 | 5.7323 | air |  |
| 8 | -36.1496 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | -16.5595 | d9 | air |  |
| 10 | infinity | 3.4966 | air | stop |
| 11 | 23.0039 | 3.481 | 1.7495 / 35.27 | element 6 |
| 12 | 66.9264 | d12 | air |  |
| 13 | -11.7574 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | -41.4349 | 0.5702 | air |  |
| 15 | 25.0665 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -10.6673 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.9285E-04 | -3.5748E-07 | -5.1052E-10 |
| 16 | 0 | 1.7821E-04 | 5.3164E-07 | 4.1018E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- The space behind the last surface, D4: 12.012, 13.733 and 10.433.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a space D4 behind the last lens, but not what follows it. The paraxial image
  lies 12.4 behind the end of D4 at every position. Filters or prisms, which the text mentions,
  probably stand there.
