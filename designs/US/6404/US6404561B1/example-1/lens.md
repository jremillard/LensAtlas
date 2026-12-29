# Zoom lens, 11 elements, 7.17 to 27.44 mm, f/2.98 to 3.69

- lens: US6404561B1/example-1
- source: US6404561B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.17 to 27.44
- f_number: 2.98 to 3.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 11 elements and 4
aspheric surfaces. The focal length is 7.17 to 27.44 mm at f/2.98 to 3.69. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.17 | 2.98 | not given | 0.9 | 10.832 | 2.298 | 5.406 | 2.442314 |
| 2 | 19.39 | 3.58 | not given | 10.875 | 3.527 | 0.3 | 9.036 | 2.411448 |
| 3 | 27.44 | 3.69 | not given | 14.065 | 1.5 | 0.3 | 9.816 | 2.402182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.634 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 25.936 | 3.78 | 1.7545 / 51.57 | element 2 |
| 3 | 131.591 | 0.1 | air |  |
| 4 | 19.149 | 3.089 | 1.4931 / 83.58 | element 3 |
| 5 | 48.179 | d5 | air |  |
| 6 | 26.434 | 0.75 | 1.7545 / 51.57 | element 4 |
| 7 | 5.738 | 3.604 | air |  |
| 8 | -16.645 | 0.65 | 1.6968 / 56.47 | element 5 |
| 9 | 13.081 | 0.5 | air |  |
| 10 | 11.585 | 2.5 | 1.84506 / 23.66 | element 6, asphere |
| 11 | 81.076 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 43.905 | 2.09 | 1.72916 / 54.67 | element 7 |
| 14 | -8.586 | 0.7 | 1.85 / 40.04 | element 8 |
| 15 | -39.965 | d15 | air |  |
| 16 | 6.982 | 3.5 | 1.58913 / 61.11 | element 9 |
| 17 | 53.652 | 1.472 | air |  |
| 18 | -329.1 | 1.859 | 1.84506 / 23.66 | element 10, asphere |
| 19 | 15.146 | 1.2 | air | asphere |
| 20 | 8.679 | 2.65 | 1.48749 / 70.44 | element 11 |
| 21 | 125.894 | d21 | air |  |
| 22 | infinity | 3 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.5964E-05 | -1.3119E-06 | -1.8275E-07 |
| 11 | 0 | 5.2847E-05 | -1.0695E-06 | -1.8285E-07 |
| 18 | 0 | 7.3476E-04 | -2.0772E-05 | -1.2834E-07 |
| 19 | 0 | 1.6025E-03 | 5.8744E-06 | 1.5147E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.17 | mm | 0.0287 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.39 | mm | 0.0776 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 27.44 | mm | 0.11 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
