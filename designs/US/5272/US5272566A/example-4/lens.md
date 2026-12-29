# Zoom lens, 8 elements, 36 to 102 mm, f/3.5 to 5.5

- lens: US5272566A/example-4
- source: US5272566A
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.5 to 5.5
- half_field_deg: 30.17 to 11.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 36 to 102 mm at f/3.5 to 5.5, with a half field of
30.17 to 11.83 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 30.17 | 4.058 | 15.165 | 6.999057 |
| 2 | 60.5 | 4.6 | 19.3 | 15.742 | 7.573 | 23.75027 |
| 3 | 102 | 5.5 | 11.83 | 22.005 | 2 | 52.836016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.569 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 19.3512 | 0.15 | air |  |
| 3 | 18.4521 | 3.2 | 1.6968 / 56.49 | element 2 |
| 4 | 37.8665 | d4 | air |  |
| 5 | -20.8416 | 1.2013 | 1.8044 / 39.58 | element 3 |
| 6 | 24.1083 | 2.2 | 1.84666 / 23.78 | element 4 |
| 7 | -168.4099 | 1 | air |  |
| 8 | infinity | 1.9091 | air | stop |
| 9 | 17.1643 | 2.195 | 1.80518 / 25.43 | element 5 |
| 10 | 10.0237 | 6.141 | 1.617 / 62.79 | element 6, asphere |
| 11 | -21.3724 | d11 | air | asphere |
| 12 | -20.9178 | 3 | 1.84666 / 23.78 | element 7 |
| 13 | -15.4328 | 2 | air |  |
| 14 | -14.1016 | 1.4 | 1.6968 / 56.49 | element 8 |
| 15 | 140.2045 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 6.5545E-05 | 6.5835E-08 | -2.1976E-09 | 2.9368E-11 |
| 11 | 0 | 5.6732E-05 | -6.5198E-08 | 2.9621E-09 | -1.7515E-11 |
| 15 | 0 | -1.8266E-05 | 6.1242E-08 | 1.2954E-10 | 1.2953E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.749 | mm | 0.095 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.837 | mm | 0.211 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
