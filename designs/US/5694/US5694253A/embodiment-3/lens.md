# Zoom lens, 16 elements, 28.8 to 194.05 mm, f/3.37 to 5.89

- lens: US5694253A/embodiment-3
- source: US5694253A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194.05
- f_number: 3.37 to 5.89
- half_field_deg: 38.3 to 6.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194.05 mm at f/3.37 to 5.89, with a half field of
38.3 to 6.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.37 | 38.3 | 2.02 | 20.4 | 6.39 | 39.21583 |
| 2 | 70.01 | 4.63 | 16.565 | 19.52 | 10.92 | 2.68 | 60.4579 |
| 3 | 194.05 | 5.89 | 6.135 | 37.4 | 1.8 | 1.1 | 78.71741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.2063 | 2 | 1.79504 / 28.6 | element 1 |
| 2 | 43.1354 | 7.6 | 1.603 / 65.4 | element 2 |
| 3 | 230.0059 | 0.1 | air |  |
| 4 | 53.6011 | 5.8 | 1.7482 / 52.3 | element 3 |
| 5 | 332.4258 | d5 | air |  |
| 6 | 145.8451 | 1.5 | 1.84042 / 43.4 | element 4, asphere |
| 7 | 16.7741 | 4.85 | air |  |
| 8 | -54.6971 | 1.2 | 1.79668 / 45.4 | element 5 |
| 9 | 71.9243 | 0.1 | air |  |
| 10 | 31.1827 | 4.5 | 1.74077 / 27.6 | element 6 |
| 11 | -43.7549 | 1.25 | air |  |
| 12 | -22.0043 | 1.2 | 1.79668 / 45.4 | element 7 |
| 13 | 39.325 | 2.6 | 1.86074 / 23 | element 8 |
| 14 | -556.5762 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 33.5095 | 3.5 | 1.62374 / 47.1 | element 9 |
| 17 | -86.9107 | 0.1 | air |  |
| 18 | 35.3386 | 3.5 | 1.48749 / 70.4 | element 10 |
| 19 | -85.2516 | 0.9 | air |  |
| 20 | -35.2615 | 1.2 | 1.80458 / 25.5 | element 11 |
| 21 | 260.8422 | d21 | air |  |
| 22 | 33.3648 | 4.8 | 1.5168 / 64.1 | element 12, asphere |
| 23 | -34.8625 | 2 | air |  |
| 24 | 59.9602 | 1.5 | 1.80384 / 33.9 | element 13 |
| 25 | 23.2197 | 1.9 | air |  |
| 26 | 152.1363 | 2.9 | 1.66755 / 42 | element 14 |
| 27 | -49.8111 | 0.1 | air |  |
| 28 | 63.6289 | 6 | 1.57501 / 41.4 | element 15 |
| 29 | -17 | 1.2 | 1.79668 / 45.4 | element 16 |
| 30 | 66.6667 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.4896E-06 | 8.2215E-09 | -5.3162E-11 | 2.7795E-13 |
| 22 | 0 | -1.9979E-05 | 1.0821E-08 | -1.0725E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70.01 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 194.05 | mm | 0.776 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 189.988). The
  patent means something else, or the number was misread.
