# Zoom lens, 7 elements, 3.7 to 11 mm, f/2.8 to 4.83

- lens: US6900947B2/example-1
- source: US6900947B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11
- f_number: 2.8 to 4.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 7 elements and 2
aspheric surfaces. The focal length is 3.7 to 11 mm at f/2.8 to 4.83. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.8 | not given | 11.278 | 3.38 | 3.236 | 1.225993 |
| 2 | 6.4 | 3.48 | not given | 4.711 | 7.938 | 2.639 | 1.268596 |
| 3 | 11 | 4.83 | not given | 1.5 | 15.835 | 0.562 | 1.171269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.705 | 0.8 | 1.77377 / 47.17 | element 1 |
| 2 | 3.391 | 1.322 | air | asphere |
| 3 | 5.368 | 1.754 | 1.84666 / 23.78 | element 2 |
| 4 | 8.849 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 25.241 | 0.8 | 1.48749 / 70.44 | element 3, asphere |
| 7 | 3.517 | 1.317 | 1.8061 / 40.72 | element 4 |
| 8 | -108.976 | 0.902 | 1.84666 / 23.78 | element 5 |
| 9 | 5.054 | 0.38 | air |  |
| 10 | 7.436 | 1.683 | 1.48749 / 70.44 | element 6 |
| 11 | -4.738 | d11 | air |  |
| 12 | 10.056 | 1.148 | 1.618 / 63.39 | element 7 |
| 13 | 59.062 | d13 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8053 | 1.162E-03 | 9.5462E-06 | 2.0237E-06 | -2.884E-08 | 0 |
| 6 | -204.29 | -8.3358E-04 | -3.1617E-04 | -1.2511E-05 | 1.5435E-05 | -3.546E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Behind surface 9 the patent prints "0.380-7.938-15.835". The last two numbers are a copy of those
  behind surface 11. The space does not change.
