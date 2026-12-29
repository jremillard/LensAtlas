# Zoom lens, 16 elements, 28.8 to 194 mm, f/3.63 to 5.85

- lens: US5694253A/embodiment-1
- source: US5694253A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 3.63 to 5.85
- half_field_deg: 38.3 to 6.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/3.63 to 5.85, with a half field of 38.3
to 6.13 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 3.63 | 38.305 | 1.7 | 18.15 | 7.76 | 38.720241 |
| 2 | 70 | 5.01 | 16.635 | 17.77 | 9.73 | 3.49 | 63.242317 |
| 3 | 194 | 5.85 | 6.13 | 37.68 | 1.8 | 1.06 | 79.19191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.4099 | 1.8 | 1.79504 / 28.6 | element 1 |
| 2 | 52.6893 | 9.9 | 1.603 / 65.4 | element 2 |
| 3 | -605.399 | 0.1 | air |  |
| 4 | 51.2562 | 5.7 | 1.7481 / 52.3 | element 3 |
| 5 | 225.6528 | d5 | air |  |
| 6 | -449.3097 | 1.5 | 1.84042 / 43.4 | element 4, asphere |
| 7 | 17.4865 | 3.9 | air |  |
| 8 | -61.4256 | 1.2 | 1.79668 / 45.4 | element 5 |
| 9 | 81.9064 | 0.1 | air |  |
| 10 | 30.3406 | 4.7 | 1.74077 / 27.6 | element 6 |
| 11 | -30.3406 | 0.7 | air |  |
| 12 | -20.6289 | 1.2 | 1.79668 / 45.4 | element 7 |
| 13 | 32.4753 | 2.4 | 1.86074 / 23 | element 8 |
| 14 | 164.1643 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 37.5993 | 3.5 | 1.62374 / 47.1 | element 9 |
| 17 | -80.255 | 0.1 | air |  |
| 18 | 25.8535 | 3.7 | 1.5168 / 64.1 | element 10 |
| 19 | -364.9115 | 1 | air |  |
| 20 | -47.3393 | 1.2 | 1.80458 / 25.5 | element 11 |
| 21 | 92.9472 | d21 | air |  |
| 22 | 24.2174 | 5 | 1.48749 / 70.4 | element 12, asphere |
| 23 | -40.0707 | 1.6 | air |  |
| 24 | 45.4318 | 1.5 | 1.80384 / 33.9 | element 13 |
| 25 | 19.2324 | 2 | air |  |
| 26 | 76.4914 | 2.7 | 1.58144 / 40.8 | element 14 |
| 27 | -62.9262 | 0.1 | air |  |
| 28 | 51.7632 | 5.9 | 1.57501 / 41.4 | element 15 |
| 29 | -17 | 1.2 | 1.79668 / 45.4 | element 16 |
| 30 | 68.8222 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 27.8 | 1.0079E-05 | 1.2863E-08 | -1.1779E-10 | 7.2601E-13 |
| 22 | 0 | -2.3691E-05 | 7.3476E-10 | -1.8113E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
