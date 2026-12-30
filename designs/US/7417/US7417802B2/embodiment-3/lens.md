# Zoom lens, 20 elements, 1 to 5.84 mm, f/1.68 to 2.65

- lens: US7417802B2/embodiment-3
- source: US7417802B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.84
- f_number: 1.68 to 2.65
- half_field_deg: 41.25 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 20 elements and 2 aspheric surfaces. The focal length is 1 to 5.84 mm at f/1.68
to 2.65, with a half field of 41.25 to 8.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d22 | d28 | d33 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.68 | 41.25 | 0.29 | 9.5 | 1.46 | 1.42 | 0.445368 |
| 2 | 3.94 | not given | not given | 7.25 | 2.54 | 0.94 | 1.94 | 0.448401 |
| 3 | 5.84 | 2.65 | 8.55 | 8.58 | 1.22 | 1.42 | 1.46 | 0.44321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.659 | 0.94 | 1.712995 / 53.9 | element 1 |
| 2 | 9.219 | 4.5 | air |  |
| 3 | -48.636 | 0.76 | 1.638539 / 55.4 | element 2 |
| 4 | 25.034 | 1.4 | air |  |
| 5 | 103.195 | 1.9 | 1.84666 / 23.9 | element 3 |
| 6 | -21.633 | 4.41 | air |  |
| 7 | 19.247 | 2.83 | 1.603112 / 60.6 | element 4 |
| 8 | -19.247 | 0.18 | air |  |
| 9 | -931.793 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 10.24 | 0.51 | air |  |
| 11 | 15.325 | 1.55 | 1.48749 / 70.2 | element 6 |
| 12 | -94.158 | 0.06 | air |  |
| 13 | 9.951 | 1.58 | 1.693501 / 53.2 | element 7 |
| 14 | -960.836 | d14 | air |  |
| 15 | 12.119 | 0.29 | 1.882997 / 40.8 | element 8 |
| 16 | 2.947 | 1 | air |  |
| 17 | -40.088 | 1.4 | 1.805181 / 25.4 | element 9 |
| 18 | -3.447 | 0.47 | 1.84862 / 40 | element 10 |
| 19 | 5.933 | 0.5 | air | asphere |
| 20 | 5.803 | 1.02 | 1.60342 / 38 | element 11 |
| 21 | -11.104 | 0.23 | 1.882997 / 40.8 | element 12 |
| 22 | -16.758 | d22 | air |  |
| 23 | infinity | 2.01 | air | stop |
| 24 | -5.111 | 0.23 | 1.638539 / 55.4 | element 13 |
| 25 | 5.111 | 1.14 | 1.68329 / 31.4 | element 14 |
| 26 | -15.68 | 1.9 | air | asphere |
| 27 | 79.346 | 1.17 | 1.43387 / 95.1 | element 15 |
| 28 | -7.368 | d28 | air |  |
| 29 | 23.538 | 0.73 | 1.603112 / 60.6 | element 16 |
| 30 | -16.898 | 0.06 | air |  |
| 31 | 15.764 | 0.29 | 1.84666 / 23.9 | element 17 |
| 32 | 6.655 | 1.58 | 1.48749 / 70.2 | element 18 |
| 33 | -10.971 | d33 | air |  |
| 34 | 13.317 | 0.85 | 1.48749 / 70.2 | element 19 |
| 35 | -8.206 | 0.26 | 1.698947 / 30.1 | element 20 |
| 36 | -32.545 | 1.46 | air |  |
| 37 | infinity | 5.85 | 1.58913 / 61.2 |  |
| 38 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 1.55464 | -1.88361E-03 | -6.82493E-05 | 0 |
| 26 | -1.54951 | 1.33596E-03 | 2.64342E-05 | -6.62544E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 3.94 | mm | 0.0158 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 5.84 | mm | 0.0234 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
