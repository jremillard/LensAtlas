# Zoom lens, 12 elements, 18.477 to 53.5 mm, f/3.63 to 5.63

- lens: US10466454B2/table-3
- source: US10466454B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.477 to 53.5
- f_number: 3.63 to 5.63
- half_field_deg: 39.44 to 14.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 12 elements and 3 aspheric surfaces. The focal length
is 18.477 to 53.5 mm at f/3.63 to 5.63, with a half field of 39.44 to 14.29 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d22 |
|---|---|---|---|---|---|---|
| 1 | 18.477 | 3.63 | 39.444 | 1 | 13.187 | 17.322517 |
| 2 | 34 | 4.663 | 21.946 | 14.075 | 5.026 | 26.487644 |
| 3 | 53.5 | 5.63 | 14.295 | 25.532 | 1 | 34.937776 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.753 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 38.695 | 5.554 | 1.59319 / 67.9 | element 2 |
| 3 | -34295.201 | d3 | air |  |
| 4 | 78.694 | 0.16 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 98.152 | 1.2 | 1.83481 / 42.73 | element 4 |
| 6 | 10.847 | 3.606 | air |  |
| 7 | -970.417 | 1 | 1.83481 / 42.73 | element 5 |
| 8 | 23.052 | 1.059 | air |  |
| 9 | 17.651 | 2.718 | 1.80518 / 25.45 | element 6 |
| 10 | 124.24 | d10 | air |  |
| 11 | 756.198 | 1.53 | 1.744 / 44.8 | element 7 |
| 12 | -42.339 | 3.919 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 10.744 | 4.744 | 1.49782 / 82.57 | element 8 |
| 15 | -14.187 | 0.8 | 1.85026 / 32.35 | element 9 |
| 16 | -36.052 | 2.298 | air |  |
| 17 | 61.167 | 0.8 | 1.7432 / 49.26 | element 10, asphere |
| 18 | 25.724 | 3.68 | air |  |
| 19 | 40.116 | 2.998 | 1.62004 / 36.4 | element 11 |
| 20 | -27.927 | 2.317 | air |  |
| 21 | -8.706 | 1 | 1.90366 / 31.27 | element 12, asphere |
| 22 | -17.386 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.92993E-06 | -3.84277E-08 | 5.03368E-10 | -1.64069E-12 |
| 17 | 0 | 4.87068E-06 | -6.89267E-08 | 0 | 0 |
| 21 | 0 | -3.24561E-05 | -9.1028E-07 | 2.25192E-08 | -6.24358E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.477 | mm | 0.0739 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.318 | mm | 0.0693 | printed | lens table of Table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.444 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.476 | mm | 0.106 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.918 | mm | 0.14 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
