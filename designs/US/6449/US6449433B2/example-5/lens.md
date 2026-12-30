# Zoom lens, 16 elements, 8.9 to 84.8 mm, f/2.43 to 3.6

- lens: US6449433B2/example-5
- source: US6449433B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 84.8
- f_number: 2.43 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 16 elements and 4
aspheric surfaces. The focal length is 8.9 to 84.8 mm at f/2.43 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d17 | d19 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2.43 | 2.486 | 41.883 | 1 | 1.988 | 2 | 2.001256 |
| 2 | 33.7 | 3.17 | 40.898 | 2.565 | 1.169 | 11.017 | 12.427 | 2.003335 |
| 3 | 84.8 | 3.6 | 95.614 | 1.25 | 1.244 | 23.82 | 6.704 | 2.00628 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.427 | 1.497 | 1.84666 / 23.82 | element 1 |
| 2 | 114.665 | 6.918 | 1.4931 / 83.58 | element 2 |
| 3 | -850.123 | 0.1 | air |  |
| 4 | 96.816 | 4.523 | 1.4931 / 83.58 | element 3 |
| 5 | 348.049 | d5 | air |  |
| 6 | 24.483 | 2 | 1.7545 / 51.57 | element 4, asphere |
| 7 | 12.754 | 11.729 | air |  |
| 8 | -33.584 | 0.8 | 1.52208 / 65.92 | element 5 |
| 9 | 21.063 | 4.926 | 1.84705 / 25 | element 6 |
| 10 | -81.045 | 0.838 | air |  |
| 11 | -40.184 | 0.8 | 1.74495 / 24.47 | element 7 |
| 12 | 99.136 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 12.436 | 3.485 | 1.7545 / 51.57 | element 8 |
| 15 | -172.448 | 1.166 | air |  |
| 16 | 375.028 | 0.8 | 1.71675 / 26.91 | element 9 |
| 17 | 30.185 | d17 | air |  |
| 18 | 16.888 | 1.922 | 1.84666 / 23.82 | element 10, asphere |
| 19 | 11.475 | d19 | air |  |
| 20 | 25.613 | 0.8 | 1.75 / 25.14 | element 11, asphere |
| 21 | 14.963 | 0.077 | air |  |
| 22 | 15.312 | 1.202 | 1.7545 / 51.57 | element 12 |
| 23 | 16.98 | 0.356 | air |  |
| 24 | 16.249 | 6.391 | 1.4931 / 83.58 | element 13 |
| 25 | -22.015 | 1.962 | air |  |
| 26 | -13.823 | 3.437 | 1.84666 / 23.82 | element 14 |
| 27 | -14.151 | d27 | air |  |
| 28 | 20.728 | 2.834 | 1.5251 / 56.38 | element 15, asphere |
| 29 | 15.822 | 1.307 | air |  |
| 30 | infinity | 3 | 1.5168 / 64.2 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.6358E-06 | 7.1481E-10 | 4.9766E-11 | 0 |
| 18 | 0 | -1.0218E-04 | -1.2797E-06 | 1.0173E-08 | -3.4395E-10 |
| 20 | 0 | -3.4705E-05 | 1.0595E-07 | -4.3764E-09 | 1.7721E-11 |
| 28 | 0 | -5.957E-06 | -5.5853E-07 | 1.1878E-08 | -1.4101E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 33.7 | mm | 0.135 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 84.8 | mm | 0.339 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is printed as 81.045 without its minus sign; only -81.045 gives the
  printed focal lengths and one image distance at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
