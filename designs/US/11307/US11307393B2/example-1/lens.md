# Zoom lens, 18 elements, 16.5 to 48.6 mm, f/2.9

- lens: US11307393B2/example-1
- source: US11307393B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.6
- f_number: 2.9
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 18 elements and 6 aspheric surfaces. The focal length is 16.5 to 48.6 mm
at f/2.9, with a half field of 41.9 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 2.9 | 41.9 | 1 | 5.987 | 29.148 | 3.38 | 10.469 | 36.361991 |
| 2 | 28.2 | 2.9 | not given | 6.434 | 7.273 | 11.186 | 9.219 | 4.634 | 49.516007 |
| 3 | 48.6 | 2.9 | not given | 31.516 | 9.41 | 4.067 | 12.327 | 1.527 | 59.480005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 444.922 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 119.286 | 4.81 | 1.72916 / 54.68 | element 2 |
| 3 | 517.614 | 0.15 | air |  |
| 4 | 60.346 | 6.5 | 1.755 / 52.32 | element 3 |
| 5 | 177.527 | d5 | air |  |
| 6 | 123.26 | 0.1 | 1.5297 / 42.7 | element 4, asphere |
| 7 | 67.227 | 1.5 | 1.7725 / 49.6 | element 5 |
| 8 | 15.727 | 8.82 | air |  |
| 9 | -47.511 | 1.7 | 1.83481 / 42.74 | element 6 |
| 10 | 108.989 | 4.86 | 1.74077 / 27.79 | element 7 |
| 11 | -49.54 | 0.1 | 1.5297 / 42.7 | element 8 |
| 12 | -50.382 | d12 | air | asphere |
| 13 | -43.191 | 0.9 | 1.713 / 53.87 | element 9 |
| 14 | 36.368 | 2.83 | 1.90366 / 31.34 | element 10 |
| 15 | 1014.485 | d15 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 40.844 | 5.72 | 1.497 / 81.54 | element 11, asphere |
| 18 | -58.146 | 0.2 | air | asphere |
| 19 | 59.425 | 6.16 | 1.603 / 65.44 | element 12 |
| 20 | -39.266 | 1.8 | 1.84666 / 23.78 | element 13 |
| 21 | -67.092 | d21 | air |  |
| 22 | -119.956 | 1.5 | 1.801 / 34.97 | element 14 |
| 23 | 19.726 | 4.42 | 1.92286 / 20.88 | element 15 |
| 24 | 48.277 | d24 | air |  |
| 25 | 37.619 | 1 | 2.001 / 29.13 | element 16 |
| 26 | 16.997 | 5.95 | 1.497 / 81.61 | element 17 |
| 27 | 143.659 | 1.69 | air |  |
| 28 | 49.008 | 8.14 | 1.497 / 81.54 | element 18, asphere |
| 29 | -32.352 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.61683E-05 | -2.82648E-08 | 4.04557E-11 | -1.8801E-14 |
| 12 | 0 | 4.6999E-06 | -9.81276E-09 | -5.19004E-11 | 4.01179E-13 |
| 17 | 0 | -9.89042E-06 | -5.22417E-09 | -3.25786E-11 | 5.66871E-14 |
| 18 | 0 | -3.00384E-06 | -3.99768E-09 | -4.11839E-11 | 3.58618E-14 |
| 28 | 0 | -6.28769E-06 | 1.27418E-08 | -1.65986E-10 | 5.48898E-13 |
| 29 | 0 | -3.21298E-06 | -1.46508E-08 | -8.5546E-11 | -9.52581E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
