# Zoom lens, 15 elements, 7.5 to 86 mm, f/2.1 to 3.6

- lens: US6449433B2/example-9
- source: US6449433B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 86
- f_number: 2.1 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 15 elements and 4
aspheric surfaces. The focal length is 7.5 to 86 mm at f/2.1 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.1 | not given | 1 | 34.166 | 1 | 1 | 2.026485 |
| 2 | 54 | 2.84 | not given | 56.319 | 4.25 | 3.613 | 6.745 | 2.044265 |
| 3 | 86 | 3.6 | not given | 60.499 | 1 | 1.086 | 18.339 | 2.063353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.273 | 1.2 | 1.83304 / 41.53 | element 1 |
| 2 | 50.609 | 6.584 | 1.4931 / 83.58 | element 2 |
| 3 | 491.903 | 0.1 | air |  |
| 4 | 50.212 | 5.97 | 1.4931 / 83.58 | element 3 |
| 5 | 293.841 | d5 | air |  |
| 6 | 53.739 | 0.8 | 1.7545 / 51.57 | element 4 |
| 7 | 11.112 | 7.57 | air |  |
| 8 | -105.475 | 0.8 | 1.76442 / 49.91 | element 5 |
| 9 | 16.958 | 6.473 | 1.77039 / 23.51 | element 6 |
| 10 | -22.262 | 0.563 | air |  |
| 11 | -19.229 | 0.8 | 1.84666 / 23.82 | element 7 |
| 12 | -140.106 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 14.098 | 2.18 | 1.83255 / 41.58 | element 8 |
| 15 | 75.309 | 4.215 | air |  |
| 16 | 13.256 | 3.141 | 1.7107 / 53.17 | element 9 |
| 17 | -15.268 | 0.8 | 1.80992 / 25.83 | element 10 |
| 18 | 7.879 | 0.274 | air |  |
| 19 | 7 | 1.461 | 1.5251 / 56.38 | element 11 |
| 20 | 13.82 | 3.133 | air | asphere |
| 21 | 21.375 | 1.301 | 1.7985 / 22.6 | element 12 |
| 22 | 2254.283 | d22 | air |  |
| 23 | 2109.616 | 0.8 | 1.64794 / 36.75 | element 13 |
| 24 | 9.838 | 2.907 | air |  |
| 25 | 21.069 | 1.316 | 1.7985 / 22.6 | element 14 |
| 26 | 59.731 | d26 | air | asphere |
| 27 | 21.61 | 1.71 | 1.84666 / 23.82 | element 15 |
| 28 | 97.515 | 1.154 | air |  |
| 29 | infinity | 3 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.6006E-05 | -1.2948E-08 | -6.9799E-10 |
| 20 | 0 | 3.9398E-04 | 3.3896E-06 | 1.1071E-07 |
| 26 | 0 | -5.3134E-05 | -5.9377E-07 | 3.0506E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 86 | mm | 0.344 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
