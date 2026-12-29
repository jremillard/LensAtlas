# Zoom lens, 16 elements, 8 to 76.8 mm, f/2.26 to 3.6

- lens: US6462886B1/example-3
- source: US6462886B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 76.8
- f_number: 2.26 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 16 elements and 4
aspheric surfaces. The focal length is 8 to 76.8 mm at f/2.26 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.26 | not given | 1 | 33.096 | 3.447 | 1 | 1.996371 |
| 2 | 35.2 | 3.23 | not given | 26.812 | 4.442 | 7.126 | 9.2 | 1.992088 |
| 3 | 76.8 | 3.6 | not given | 42.672 | 1 | 17.213 | 1.334 | 1.984939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.161 | 1 | 1.834 / 37.05 | element 1 |
| 2 | 45.205 | 7.701 | 1.4931 / 83.58 | element 2 |
| 3 | -932.575 | 0.1 | air |  |
| 4 | 44.823 | 5.511 | 1.4931 / 83.58 | element 3 |
| 5 | 999.77 | d5 | air |  |
| 6 | 39.542 | 0.8 | 1.7545 / 51.57 | element 4, asphere |
| 7 | 10.617 | 7.125 | air |  |
| 8 | -19.096 | 1.687 | 1.80741 / 31.59 | element 5 |
| 9 | -16.075 | 0.8 | 1.6228 / 56.88 | element 6 |
| 10 | 35.348 | 0.1 | air |  |
| 11 | 25.88 | 4.174 | 1.84666 / 23.82 | element 7 |
| 12 | -28.581 | 0.561 | air |  |
| 13 | -21.228 | 0.8 | 1.7985 / 22.6 | element 8 |
| 14 | -107.562 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 9.362 | 3.491 | 1.4931 / 83.58 | element 9 |
| 17 | 146.788 | 1.852 | air |  |
| 18 | 9.017 | 2.692 | 1.4931 / 83.58 | element 10 |
| 19 | 411.223 | 0.318 | air |  |
| 20 | -48.225 | 0.8 | 1.70055 / 30.11 | element 11 |
| 21 | 12.689 | 0.435 | air |  |
| 22 | 11.089 | 1.214 | 1.7985 / 22.6 | element 12 |
| 23 | 14.207 | 0.598 | air |  |
| 24 | 48.907 | 0.8 | 1.744 / 44.93 | element 13, asphere |
| 25 | 16.219 | d25 | air | asphere |
| 26 | 19.962 | 1.747 | 1.7545 / 51.57 | element 14 |
| 27 | 156.771 | 0.88 | air |  |
| 28 | -24.38 | 1.683 | 1.7545 / 51.57 | element 15 |
| 29 | -13.735 | 0.116 | air |  |
| 30 | -13.467 | 4.997 | 1.75 / 25.14 | element 16 |
| 31 | -26.567 | d31 | air | asphere |
| 32 | infinity | 3 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 7.9711E-06 | -2.6704E-08 | -4.8577E-11 |
| 24 | 0 | -7.393E-04 | 4.7872E-06 | -2.3504E-07 |
| 25 | 0 | -1.72E-04 | 1.1137E-05 | -1.3472E-07 |
| 31 | 0 | -1.3164E-05 | -3.4066E-07 | 3.9948E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35.2 | mm | 0.141 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 76.8 | mm | 0.307 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
