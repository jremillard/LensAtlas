# Zoom lens, 13 elements, 1 to 40 mm, f/2.22 to 4

- lens: US7623299B2/embodiment-2
- source: US7623299B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 40
- f_number: 2.22 to 4
- half_field_deg: 34.6 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 5 aspheric surfaces. The focal length is 1 to 40 mm at f/2.22 to 4, with a half field
of 34.6 to 0.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.22 | 34.6 | 0.40001 | 15.68586 | 4.6364 | 0.42737 |
| 2 | 20 | not given | 1.62 | 14.20236 | 1.8835 | 0.8516 | 4.21218 |
| 3 | 40 | 4 | 0.8 | 15.68574 | 0.40001 | 1.93045 | 3.13345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.1956 | 1.1017 | 1.58913 / 61.2526 | element 1 |
| 2 | 40.001 | 4.0001 | air |  |
| 3 | -457.8264 | 1.5 | 1.65844 / 50.8546 | element 2 |
| 4 | -56.269 | 0.9 | air |  |
| 5 | 14.2791 | 0.9 | 1.92286 / 20.8835 | element 3 |
| 6 | 11.5003 | 2.9194 | 1.4565 / 90.2697 | element 4 |
| 7 | -21.2417 | 0.4 | 1.5168 / 64.1983 | element 5 |
| 8 | 595.1446 | 0.05 | air |  |
| 9 | 12.172 | 1.1456 | 1.713 / 53.9389 | element 6, asphere |
| 10 | 14.6323 | d10 | air |  |
| 11 | 20.4083 | 0.225 | 1.883 / 40.8054 | element 7 |
| 12 | 3.1099 | 1.5 | air |  |
| 13 | -3.1147 | 0.2 | 1.7725 / 49.6243 | element 8 |
| 14 | 3.5001 | 0.722 | 1.84666 / 23.7848 | element 9 |
| 15 | -27.8718 | d15 | air |  |
| 16 | infinity | 0.725 | air | stop |
| 17 | 5.674 | 0.7 | 1.58313 / 59.4596 | element 10, asphere |
| 18 | -10.6219 | 0.4 | air | asphere |
| 19 | 8.3468 | 1 | 1.5168 / 64.1983 | element 11 |
| 20 | infinity | 0.6362 | 1.84666 / 23.7848 | element 12 |
| 21 | 5.7586 | d21 | air |  |
| 22 | 4.4476 | 0.757 | 1.48749 / 70.4412 | element 13, asphere |
| 23 | -6.2578 | d23 | air | asphere |
| 24 | infinity | 1.5937 | 1.5168 / 64.1983 |  |
| 25 | infinity | 0.6 | air |  |
| 26 | infinity | 0.215 | 1.55232 / 63.4241 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.375 | 1.55671 / 58.5624 |  |
| 29 | infinity | 0.398199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.2E-06 | -1.52E-07 | 9.54E-09 | -1.7E-10 |
| 17 | 0 | 5.34E-04 | -3.68E-04 | 1.36E-04 | 1.71E-05 |
| 18 | 0 | 2.33E-03 | -4.69E-04 | 1.88E-04 | 1.04E-05 |
| 22 | 0 | -5.42E-04 | 4.06E-05 | -1.81E-04 | 1.09E-04 |
| 23 | 0 | 3.35E-03 | -7.96E-05 | -1.13E-04 | 9.91E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
