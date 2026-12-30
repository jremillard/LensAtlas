# Zoom lens, 6 elements, 39.301 to 111.012 mm, f/4.76 to 10.9

- lens: US6480342B1/embodiment-6
- source: US6480342B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.301 to 111.012
- f_number: 4.76 to 10.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39.301 to 111.012 mm at f/4.76 to 10.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 39.301 | 4.76 | not given | 12.99 | 9.12 |
| 2 | 70.051 | 7.6 | not given | 5.28 | 36.5 |
| 3 | 111.012 | 10.9 | not given | 1.64 | 72.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 461.1 | 1.45 | 1.6935 / 53.2 | element 1 |
| 2 | 55.393 | 3.97 | air | asphere |
| 3 | 58.251 | 1.7 | 1.6727 / 32.1 | element 2 |
| 4 | 18.388 | 8.44 | 1.56384 / 60.7 | element 3 |
| 5 | -14.685 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -98.256 | 1.6 | 1.58313 / 59.38 | element 4 |
| 8 | 43.393 | 1.25 | air | asphere |
| 9 | 34.229 | 3.71 | 1.54814 / 45.79 | element 5 |
| 10 | -43.523 | 4.39 | air |  |
| 11 | -10.66 | 1.55 | 1.713 / 53.87 | element 6 |
| 12 | -46.608 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 8.736 | 7.0798E-05 | 3.47056E-07 | 7.62762E-09 | -1.38761E-10 | 2.17801E-12 |
| 8 | -12.046 | -4.38457E-05 | -2.55084E-07 | -5.8943E-09 | 6.57033E-11 | -8.03235E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.301 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 70.051 | mm | 0.28 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 111.012 | mm | 0.444 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 2, A8. The table gives -7.62762E-09, and this file uses 7.62762E-09
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 16 times smaller, and over the field about 21 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 8: the last coefficient is printed as "A" without a number; it is taken as A12, like that
  of surface 2.
