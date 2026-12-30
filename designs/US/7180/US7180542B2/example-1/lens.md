# Zoom lens, 12 elements, 5 to 24 mm, f/3.4 to 3.26

- lens: US7180542B2/example-1
- source: US7180542B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 24
- f_number: 3.4 to 3.26
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device and digital camera having the
imaging lens device". It has 12 elements and 5 aspheric surfaces. The focal length is 5 to 24 mm at
f/3.4 to 3.26, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.4 | 3 | 0.74 | 13.079 | 5.906 | 3.525 | 1.101789 |
| 2 | 15 | 3.25 | not given | 10.098 | 3.722 | 2.05 | 7.381 | 1.105195 |
| 3 | 24 | 3.26 | not given | 12.849 | 0.97 | 3.216 | 6.215 | 1.105569 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.726 | 0.85 | 1.84666 / 23.82 | element 1 |
| 2 | 15.576 | 2.058 | air |  |
| 3 | infinity | 11.5 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 33.443 | 3 | 1.62041 / 60.29 | element 2 |
| 6 | -27.845 | 0.1 | air |  |
| 7 | 19.29 | 2.5 | 1.63854 / 55.62 | element 3 |
| 8 | 569.934 | d8 | air |  |
| 9 | -72.357 | 0.8 | 1.522 / 52.2 | element 4, asphere |
| 10 | 6.402 | 2.055 | air | asphere |
| 11 | -5.258 | 0.75 | 1.7545 / 51.57 | element 5 |
| 12 | 29.887 | 1.71 | 1.84666 / 23.82 | element 6 |
| 13 | -13.462 | d13 | air |  |
| 14 | infinity | 0.43 | air | stop |
| 15 | 15.966 | 1.5 | 1.8061 / 40.72 | element 7 |
| 16 | -172.905 | 6.573 | air |  |
| 17 | 12.407 | 2.904 | 1.48749 / 70.44 | element 8 |
| 18 | -8.734 | 0.85 | 1.84666 / 23.82 | element 9 |
| 19 | -60.848 | d19 | air |  |
| 20 | 7.586 | 0.95 | 1.84506 / 23.66 | element 10, asphere |
| 21 | 5.428 | 1 | air |  |
| 22 | 6.987 | 2.6 | 1.53172 / 48.84 | element 11 |
| 23 | -39.112 | d23 | air |  |
| 24 | -24.125 | 1.5 | 1.5251 / 56.38 | element 12, asphere |
| 25 | -49.443 | 0.629 | air | asphere |
| 26 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.6 | air |  |
| 28 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 1.3728318E-03 | -1.3493699E-05 | 4.7509623E-07 |
| 10 | 0 | 1.126534E-03 | 1.5685648E-05 | 4.0463823E-06 |
| 20 | 0 | 4.8807721E-05 | 1.4566395E-06 | 2.06893E-07 |
| 24 | 0 | -9.6805708E-04 | 1.7138459E-04 | -1.3824254E-05 |
| 25 | 0 | -5.9943279E-04 | 1.8792404E-04 | -1.6040459E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
