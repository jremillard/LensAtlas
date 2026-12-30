# Zoom lens, 18 elements, 19.045 to 268.977 mm, f/3.59 to 6.83

- lens: US11150450B2/example-6
- source: US11150450B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.045 to 268.977
- f_number: 3.59 to 6.83
- half_field_deg: 36.71 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 18 elements and 2 aspheric surfaces. The focal length is 19.045 to 268.977 mm at
f/3.59 to 6.83, with a half field of 36.71 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.045 | 3.587 | 36.709 | 1.828 | 31.843 | 1.576 | 7.287 | 1.958 | 35.273648 |
| 2 | 72.46 | 5.2 | 11.088 | 28.482 | 7.71 | 6.092 | 2.774 | 9.483 | 60.429015 |
| 3 | 268.977 | 6.834 | 3.022 | 71.318 | 1.422 | 6.564 | 2.298 | 1.985 | 91.85575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.215 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 62.595 | 8.908 | 1.48749 / 70.44 | element 2 |
| 3 | 1135.977 | 0.131 | air |  |
| 4 | 78.697 | 5.383 | 1.48749 / 70.44 | element 3 |
| 5 | 378.711 | d5 | air |  |
| 6 | 66.428 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 15.779 | 7.183 | air |  |
| 8 | -40.121 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 60.192 | 1.918 | air |  |
| 10 | 35.463 | 4.379 | 1.84666 / 23.78 | element 6 |
| 11 | -50.277 | 0.889 | air |  |
| 12 | -29.56 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | 329.661 | d13 | air |  |
| 14 | 26.18 | 3.243 | 1.618 / 63.39 | element 8 |
| 15 | 89.539 | 0.168 | 1.5138 / 52.97 | element 9 |
| 16 | 171.097 | 2.487 | air | asphere |
| 17 | infinity | 1.313 | air | stop |
| 18 | 50.692 | 1.182 | 1.84666 / 23.78 | element 10 |
| 19 | 25.518 | 5.838 | 1.497 / 81.61 | element 11 |
| 20 | -32.203 | d20 | air |  |
| 21 | -104.742 | 1.182 | 1.7725 / 49.62 | element 12 |
| 22 | 16.159 | 3.693 | 1.68893 / 31.16 | element 13 |
| 23 | 56.365 | d23 | air | asphere |
| 24 | 121.993 | 3.526 | 1.58913 / 61.25 | element 14 |
| 25 | -30.29 | 0.131 | air |  |
| 26 | 29.497 | 5.64 | 1.54814 / 45.82 | element 15 |
| 27 | -24.201 | 1.313 | 1.92119 / 23.96 | element 16 |
| 28 | -159.522 | d28 | air |  |
| 29 | 363.383 | 1.924 | 1.84666 / 23.78 | element 17 |
| 30 | -76.338 | 1.182 | 1.7725 / 49.62 | element 18 |
| 31 | 36.527 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 61.412 | 2.5482E-05 | -4.1642E-08 | 9.8372E-10 | -8.7731E-12 | 2.7162E-14 |
| 23 | 0 | -8.1762E-06 | -3.7556E-09 | -1.3241E-10 | 6.2634E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.045 | mm | 0.0762 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.275 | mm | 0.141 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 72.46 | mm | 0.29 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 268.977 | mm | 1.08 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
