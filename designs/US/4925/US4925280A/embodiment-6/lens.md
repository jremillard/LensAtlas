# Zoom lens, 7 elements, 9 to 54 mm, f/2.8

- lens: US4925280A/embodiment-6
- source: US4925280A
- example: Embodiment 6, in text.md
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d8 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | not given | 2.455 | 44.393 | 3.785 | 14.983409 |
| 2 | 22 | 2.8 | not given | 23.574 | 19.135 | 1.288 | 17.480928 |
| 3 | 54 | 2.8 | not given | 44.047 | 0.859 | 2.669 | 16.098945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.9574 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 25.3159 | 10.5 | 1.56965 / 49.33 | element 2 |
| 3 | -299.5508 | d3 | air |  |
| 4 | -58.2636 | 1 | 1.883 / 40.78 | element 3 |
| 5 | 11.901 | 2.4997 | air | asphere |
| 6 | 21.5836 | 2.9996 | 1.84666 / 23.78 | element 4 |
| 7 | 160.2411 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 8.3005 | 7.0603 | 1.7495 / 35.27 | element 5 |
| 10 | -29.8276 | 0.9885 | air |  |
| 11 | -9.2429 | 0.6 | 1.84666 / 23.78 | element 6 |
| 12 | 6.4901 | 2.1375 | air | asphere |
| 13 | 11.3449 | 4.5875 | 1.60311 / 60.7 | element 7 |
| 14 | -9.194 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.3805E-05 | -2.5972E-07 | -2.8896E-09 |
| 12 | 0 | 6.9054E-05 | -1.864E-05 | -6.6155E-07 |
| 14 | 0 | 1.3577E-04 | 3.4653E-06 | 1.0039E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a last space of 2.584, 5.081 and 3.7 mm (D4). The image lies 12.4 mm behind its
  end at every position. The parts in between, such as a light splitter and filters, are not in the
  table.
