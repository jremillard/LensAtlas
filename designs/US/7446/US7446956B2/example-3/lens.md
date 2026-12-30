# Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.66

- lens: US7446956B2/example-3
- source: US7446956B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 16.5
- f_number: 2.86 to 5.66
- half_field_deg: 38.65 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 7 elements and 4 aspheric surfaces. The focal length is 4.81 to 16.5
mm at f/2.86 to 5.66, with a half field of 38.65 to 12.35 degrees. The table gives 3 positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.86 | 38.65 | 15.03371 | 4.85236 | 0.885339 |
| 2 | 8.8 | not given | not given | 6.66824 | 10.19407 | 0.885508 |
| 3 | 16.5 | 5.66 | 12.35 | 1.96205 | 20.50264 | 0.886033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65 | 1.1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.5216 | 2.5 | air | asphere |
| 3 | 11.5186 | 1.75 | 1.9068 / 21.15 | element 2, asphere |
| 4 | 34.176 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.7975 | 1.65 | 1.6935 / 53.22 | element 3, asphere |
| 7 | 119.2231 | 0.3 | air |  |
| 8 | 9.9279 | 1.7 | 1.816 / 46.63 | element 4 |
| 9 | -12.4084 | 0.6 | 1.90366 / 31.31 | element 5 |
| 10 | 4.3266 | 0.7 | air |  |
| 11 | 11.5176 | 1.3 | 1.51823 / 58.89 | element 6 |
| 12 | -17.4568 | d12 | air |  |
| 13 | 11.5 | 1.7 | 1.456 / 91.2 | element 7, asphere |
| 14 | -1250.3048 | 3.24257 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.85 | 2.1949E-04 | 7.0941E-06 | -2.359E-07 | 3.6597E-09 |
| 3 | 1.2992 | -1.2309E-05 | 0 | 0 | 0 |
| 6 | -0.5645 | -1.0143E-05 | 0 | 0 | 0 |
| 13 | 0.969 | -1.074E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.65 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
