# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.35 to 5.97

- lens: US7672063B2/embodiment-2
- source: US7672063B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.35 to 5.97
- half_field_deg: 40.515 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 15
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm at f/3.35 to 5.97, with a
half field of 40.515 to 4.51 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.35 | 40.515 | 1.3 | 23.5921 | 5.9544 | 8.3 | 0.500568 |
| 2 | 26.5 | 4.34 | 17.375 | 11.2697 | 9.2365 | 3.111 | 26.008 | 0.5085 |
| 3 | 70 | 5.76 | 6.865 | 25.3549 | 3.2698 | 1.3154 | 45.1954 | 0.5237 |
| 4 | 107.09 | 5.97 | 4.51 | 31.7795 | 1.3001 | 0.565 | 47.9808 | 0.527715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.4028 | 1.2 | 1.94594 / 17.98 | element 1 |
| 2 | 42.5677 | 4.59 | 1.497 / 81.54 | element 2 |
| 3 | -537.4198 | 0.5 | air |  |
| 4 | 39.0113 | 2.7 | 1.6516 / 58.55 | element 3 |
| 5 | 77.6461 | d5 | air |  |
| 6 | -9534.4885 | 1 | 1.75512 / 45.6 | element 4 |
| 7 | 12.2599 | 3.46 | air | asphere |
| 8 | -103.9466 | 0.85 | 1.755 / 52.32 | element 5 |
| 9 | 13.9339 | 0.1 | air |  |
| 10 | 14.7452 | 3.9 | 1.8081 / 22.76 | element 6 |
| 11 | -51.2284 | 0.55 | air |  |
| 12 | -30.6653 | 0.85 | 1.72916 / 54.68 | element 7 |
| 13 | 44.9463 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 20.3442 | 3 | 1.603 / 65.44 | element 8 |
| 16 | -24.9534 | 0.99 | air |  |
| 17 | 124.7047 | 3.06 | 1.497 / 81.54 | element 9 |
| 18 | -11.8805 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | -127.4333 | 1.3 | air |  |
| 20 | -10.9126 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -15.6425 | d21 | air | asphere |
| 22 | 19.0172 | 3.5 | 1.60602 / 57.44 | element 12 |
| 23 | -22.3445 | 0.55 | air | asphere |
| 24 | 21.0004 | 2.73 | 1.603 / 65.44 | element 13 |
| 25 | -27.6886 | 0.83 | 1.7725 / 49.6 | element 14 |
| 26 | 12.7364 | 11.97 | air |  |
| 27 | 55.9442 | 2.3 | 1.497 / 81.54 | element 15 |
| 28 | -49.2311 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1157 | -2.7498E-05 | -2.8064E-07 | 6.4186E-10 | -1.9058E-11 |
| 21 | 0.703 | -4.9158E-05 | -5.5488E-07 | 3.6881E-09 | -4.8249E-11 |
| 23 | 7.2691 | 1.9959E-04 | 1.2361E-06 | -1.5916E-08 | 4.919E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 26.7492). The
  patent means something else, or the number was misread.
- Position 2: the spaces agree with the printed total length of 107.82 mm, and the image height of
  8.5 mm follows from them. The focal length is 26.75 mm; the printed 26.5 mm is a rounded name of
  the setting.
