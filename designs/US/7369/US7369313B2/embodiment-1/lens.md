# Zoom lens, 13 elements, 1 to 9.07 mm, f/1.85 to 2.92

- lens: US7369313B2/embodiment-1
- source: US7369313B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.07
- f_number: 1.85 to 2.92
- half_field_deg: 32.67 to 3.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 13
elements and 4 aspheric surfaces. The focal length is 1 to 9.07 mm at f/1.85 to 2.92, with a half
field of 32.67 to 3.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 32.67 | 0.163 | 3.295 | 1.337 | 0.29 | 0.452668 |
| 2 | 4.09 | 2.59 | 7.505 | 2.309 | 1.149 | 0.445 | 1.182 | 0.451659 |
| 3 | 9.07 | 2.92 | 3.315 | 3.313 | 0.145 | 1.333 | 0.294 | 0.452707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5497 | 0.145 | 1.92286 / 20.9 | element 1 |
| 2 | 5.2554 | 0.594 | 1.755 / 52.3 | element 2 |
| 3 | -35.5258 | 0.036 | air |  |
| 4 | 4.1675 | 0.35 | 1.835 / 43 | element 3 |
| 5 | 13.2312 | d5 | air |  |
| 6 | 13.2312 | 0.073 | 1.883 / 40.8 | element 4 |
| 7 | 1.6464 | 0.316 | air |  |
| 8 | -1.7372 | 0.073 | 1.835 / 43 | element 5 |
| 9 | 2.0883 | 0.336 | 1.92286 / 20.9 | element 6 |
| 10 | -10.6137 | d10 | air |  |
| 11 | infinity | 0.309 | air | stop |
| 12 | 4.5831 | 0.799 | 1.883 / 40.8 | element 7 |
| 13 | -3.0345 | 0.082 | air |  |
| 14 | -2.3375 | 0.073 | 1.84666 / 23.8 | element 8 |
| 15 | -13.1923 | d15 | air |  |
| 16 | 4.3011 | 0.437 | 1.48749 / 70.4 | element 9, asphere |
| 17 | -2.5447 | d17 | air |  |
| 18 | -6.3905 | 0.163 | 1.6935 / 53.3 | element 10 |
| 19 | 2.1222 | 0.234 | air | asphere |
| 20 | 2.2351 | 0.561 | 1.7725 / 49.6 | element 11, asphere |
| 21 | -5.4255 | 0.405 | air | asphere |
| 22 | -37.9247 | 0.091 | 1.92286 / 20.9 | element 12 |
| 23 | 4.5382 | 0.218 | air |  |
| 24 | 4.2752 | 0.358 | 1.48749 / 70.4 | element 13 |
| 25 | -4.197 | 0.857 | air |  |
| 26 | infinity | 0.372 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 1.90068 | -2.68514E-02 | -1.8499E-03 | 2.19751E-03 | -7.09103E-04 |
| 19 | -0.444054 | -5.32129E-03 | -4.30771E-03 | 1.65972E-04 | 3.00693E-03 |
| 20 | 1.440071 | -2.4763E-02 | -9.41675E-03 | 3.81926E-03 | -3.65922E-03 |
| 21 | 0 | 8.3737E-03 | 1.72757E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.453 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.09 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.453 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.07 | mm | 0.0363 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.453 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
