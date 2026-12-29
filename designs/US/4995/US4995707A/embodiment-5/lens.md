# Zoom lens, 8 elements, 9 to 54 mm, f/2.8

- lens: US4995707A/embodiment-5
- source: US4995707A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8, with a half field of 25 to 4.45
degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d7 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 2.489 | 2.814 | 48.935 | 13.896187 |
| 2 | 22 | 2.8 | not given | 30.903 | 8.389 | 14.945 | 13.896304 |
| 3 | 54 | 2.8 | 4.45 | 50.653 | 1.085 | 2.5 | 13.896095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.1613 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 29.3748 | 11.9992 | 1.56965 / 49.33 | element 2 |
| 3 | -1396.0868 | d3 | air |  |
| 4 | -72.4728 | 1.4994 | 1.883 / 40.78 | element 3 |
| 5 | 18.504 | d5 | air | asphere |
| 6 | 25.5094 | 2.5 | 1.84666 / 23.78 | element 4 |
| 7 | 52.2879 | d7 | air |  |
| 8 | infinity | 1.4897 | air | stop |
| 9 | 7.661 | 7.1234 | 1.7495 / 35.27 | element 5 |
| 10 | 13.3898 | 1 | air |  |
| 11 | -9.0159 | 0.4722 | 1.84666 / 23.78 | element 6 |
| 12 | 10.6172 | 1.5614 | air |  |
| 13 | 73.9218 | 2.1999 | 1.60311 / 60.7 | element 7 |
| 14 | -8.9871 | 0.225 | air |  |
| 15 | 8.5874 | 1.7975 | 1.60311 / 60.7 | element 8 |
| 16 | 72.2936 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.6601E-05 | -8.3828E-08 | 1.0232E-10 |
| 16 | 0 | 1.9124E-04 | 3.6872E-06 | -5.1573E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
