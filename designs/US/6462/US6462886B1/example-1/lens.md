# Zoom lens, 17 elements, 7.8 to 74.5 mm, f/2.17 to 3.6

- lens: US6462886B1/example-1
- source: US6462886B1
- example: Example 1 (table 1) in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 74.5
- f_number: 2.17 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 17 elements and 4
aspheric surfaces. The focal length is 7.8 to 74.5 mm at f/2.17 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d25 | d31 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 2.17 | 1 | 33.775 | 2.361 | 1 | 2.274872 |
| 2 | 34.1 | 3.11 | 38.466 | 3.11 | 8.69 | 8.826 | 2.274607 |
| 3 | 74.5 | 3.6 | 63.228 | 1 | 18.107 | 2.802 | 2.277702 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.331 | 1 | 1.84894 / 32.94 | element 1 |
| 2 | 70.39 | 5.416 | 1.4931 / 83.58 | element 2 |
| 3 | -597.775 | 0.1 | air |  |
| 4 | 63.909 | 4.632 | 1.4931 / 83.58 | element 3 |
| 5 | 682.906 | d5 | air |  |
| 6 | 30.052 | 0.8 | 1.7545 / 51.57 | element 4, asphere |
| 7 | 10.921 | 7.918 | air |  |
| 8 | -21.486 | 2.383 | 1.84844 / 30.38 | element 5 |
| 9 | -14.983 | 0.8 | 1.66983 / 54.97 | element 6 |
| 10 | 23.472 | 0.1 | air |  |
| 11 | 21.626 | 4.584 | 1.84791 / 28.1 | element 7 |
| 12 | -34.973 | 0.919 | air |  |
| 13 | -21.013 | 0.8 | 1.7985 / 22.6 | element 8 |
| 14 | -56.826 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 9.323 | 4.442 | 1.4931 / 83.58 | element 9 |
| 17 | 116.438 | 1.398 | air |  |
| 18 | 9.532 | 2.748 | 1.4931 / 83.58 | element 10 |
| 19 | -234.166 | 0.323 | air |  |
| 20 | -37.057 | 0.8 | 1.68108 / 31.68 | element 11 |
| 21 | 11.49 | 0.1 | air |  |
| 22 | 10.262 | 1.301 | 1.7985 / 22.6 | element 12 |
| 23 | 14.389 | 0.629 | air |  |
| 24 | 54.649 | 0.8 | 1.71944 / 40.11 | element 13, asphere |
| 25 | 16.014 | d25 | air | asphere |
| 26 | 21.695 | 1.901 | 1.7545 / 51.57 | element 14 |
| 27 | -170.024 | 0.813 | air |  |
| 28 | -21.114 | 1.909 | 1.7545 / 51.57 | element 15 |
| 29 | -11.436 | 0.173 | air |  |
| 30 | -11.07 | 6 | 1.78472 / 24.43 | element 16 |
| 31 | -21.499 | d31 | air | asphere |
| 32 | infinity | 3 | 1.5168 / 64.2 | element 17 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.1027E-05 | -3.9875E-09 | -5.3394E-11 |
| 24 | 0 | -7.352E-04 | 3.7052E-06 | -2.7495E-07 |
| 25 | 0 | -1.6554E-04 | 9.7331E-06 | -1.6502E-07 |
| 31 | 0 | -1.0302E-05 | -1.7042E-07 | 1.6382E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.05 | printed | Example 1 (table 1) in text.md |
| f_2 | focal length | position 2 | 34.1 | mm | 0.05 | printed | Example 1 (table 1) in text.md |
| f_3 | focal length | position 3 | 74.5 | mm | 0.05 | printed | Example 1 (table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon = 1 + K.
- The patent prints 0.73520 x 10^-3 for A4 of surface 24. The minus sign is lost: with it the light
  over the whole field is sharp to about 0.01 mm at all three positions, as printed it is spread
  over about 1 mm.
- The shortest focal length is printed as 7.8; the table gives 7.760.
- The table was read by an AI from the text of the patent and traced before it was taken.
