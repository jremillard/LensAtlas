# Zoom lens, 13 elements, 1 mm, f/1.69

- lens: US7623299B2/embodiment-1
- source: US7623299B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.69.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.4272 | 0.7143 | 1.58913 / 61.2526 | element 1 |
| 2 | 23.1849 | 3.8095 | air |  |
| 3 | 34.5194 | 1.4285 | 1.65844 / 50.8546 | element 2 |
| 4 | -78.6878 | 0.0476 | air |  |
| 5 | 16.8966 | 0.452 | 1.84666 / 23.7848 | element 3 |
| 6 | 11.4598 | 1.9047 | 1.4565 / 90.2697 | element 4 |
| 7 | -31.6475 | 0.3809 | 1.5168 / 64.1983 | element 5 |
| 8 | 164.8605 | 0.0476 | air |  |
| 9 | 11.8892 | 1.2455 | 1.6935 / 53.2008 | element 6, asphere |
| 10 | 19.4598 | 0.3809 | air |  |
| 11 | 34.0912 | 0.314 | 1.883 / 40.8054 | element 7 |
| 12 | 3.254 | 1.4285 | air |  |
| 13 | -5.0131 | 0.1905 | 1.7725 / 49.6243 | element 8 |
| 14 | 3.6344 | 0.8444 | 1.84666 / 23.7848 | element 9 |
| 15 | -64.4255 | 14.3532 | air |  |
| 16 | infinity | 0.6905 | air | stop |
| 17 | 4.7618 | 0.807 | 1.58313 / 59.4596 | element 10, asphere |
| 18 | 13.452 | 3.3226 | air | asphere |
| 19 | 5.8528 | 0.5562 | 1.58313 / 59.4596 | element 11, asphere |
| 20 | -9.7289 | 0.2143 | 1.84666 / 23.7848 | element 12 |
| 21 | 5.8251 | 0.7084 | 1.72342 / 37.9941 | element 13 |
| 22 | -5.7626 | 1.793 | air |  |
| 23 | infinity | 1.5178 | 1.5168 / 64.1983 |  |
| 24 | infinity | 0.5714 | air |  |
| 25 | infinity | 0.2048 | 1.55232 / 63.4241 |  |
| 26 | infinity | 0.3809 | air |  |
| 27 | infinity | 0.3571 | 1.55671 / 58.5624 |  |
| 28 | infinity | 0.3851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.27E-05 | 9.63E-08 | 2.87E-09 | -4.03E-11 |
| 17 | 0 | -1.69E-03 | -1.32E-03 | -6.14E-05 | 1.72E-05 |
| 18 | 0 | -8.08E-04 | -1.71E-03 | 2.71E-05 | 1.71E-05 |
| 19 | 0 | -4.19E-03 | 1.07E-04 | -1.58E-04 | 3.44E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
