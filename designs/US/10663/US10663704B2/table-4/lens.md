# Zoom lens, 13 elements, 18.4 to 52.003 mm, f/3.61 to 5.91

- lens: US10663704B2/table-4
- source: US10663704B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 52.003
- f_number: 3.61 to 5.91
- half_field_deg: 40.53 to 14.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 13 elements and 3 aspheric surfaces. The focal length is 18.4
to 52.003 mm at f/3.61 to 5.91, with a half field of 40.53 to 14.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 18.40048 | 3.61 | 40.53 | 0.80071 | 2.13426 | 15.05176 | 12.554687 |
| 2 | 31.98644 | not given | not given | 5.95143 | 1.7605 | 5.61892 | 20.486968 |
| 3 | 52.00321 | 5.91 | 14.49 | 26.60461 | 3.65797 | 1.37201 | 26.878867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.0356 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 55.9729 | 5 | 1.755 / 52.34 | element 2 |
| 3 | -643.8314 | d3 | air |  |
| 4 | 35.8382 | 1 | 1.90366 / 31.31 | element 3, asphere |
| 5 | 14.3439 | 7 | air |  |
| 6 | -34.7156 | 1 | 1.8042 / 46.51 | element 4 |
| 7 | -191.4209 | 0.1 | air |  |
| 8 | 25.5833 | 3.8 | 1.92286 / 20.88 | element 5 |
| 9 | -101.7184 | d9 | air |  |
| 10 | -33.0329 | 1 | 1.8061 / 33.27 | element 6 |
| 11 | 76.6963 | d11 | air |  |
| 12 | 28.6596 | 1 | 1.8042 / 46.51 | element 7 |
| 13 | 321.1835 | 0.7 | air |  |
| 14 | 11.0584 | 2.6 | 1.755 / 52.34 | element 8 |
| 15 | -30.7509 | 0.6 | 1.84666 / 23.78 | element 9 |
| 16 | 34.0209 | 1 | air |  |
| 17 | infinity | 4.3637 | air | stop |
| 18 | -213.7328 | 1 | 1.5168 / 63.88 | element 10, asphere |
| 19 | -32.7498 | 1 | air | asphere |
| 20 | -18.3365 | 4 | 1.51823 / 58.82 | element 11 |
| 21 | -4.8697 | 1 | 1.816 / 46.59 | element 12 |
| 22 | -214.8274 | 0.1 | air |  |
| 23 | 35.1245 | 2 | 1.85026 / 32.35 | element 13 |
| 24 | -88.3809 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.1882 | 3.23414E-06 | -6.04464E-08 | 3.00631E-10 | -5.96901E-13 |
| 18 | 0 | 7.12812E-04 | 1.59375E-05 | -4.04113E-07 | 4.21273E-08 |
| 19 | 0 | 8.0344E-04 | 1.64331E-05 | -4.58692E-07 | 4.02611E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.40048 | mm | 0.0736 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.55463 | mm | 0.0502 | printed | lens table of Table 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.53 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 31.98644 | mm | 0.128 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.48689 | mm | 0.0819 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 52.00321 | mm | 0.208 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.87882 | mm | 0.108 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
