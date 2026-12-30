# Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8

- lens: US6081385A/embodiment-6
- source: US6081385A
- example: TABLE 6 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.75 to 155.4
- f_number: 4.6 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system design and production method". It
has 14 elements and 4 aspheric surfaces. The focal length is 22.75 to 155.4 mm at f/4.6 to 5.8. The
table gives 3 positions.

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

| position | focal length | F-number | d6 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 22.75 | 4.6 | 1.3 | 15.155 | 4.193 | 33.00166 |
| 2 | 60 | 5.22 | 20.632 | 7.948 | 0.937 | 49.13274 |
| 3 | 155.4 | 5.8 | 33.92 | 1.2 | 0.7 | 62.6975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.644 | 0.85 | 1.8335 / 21 | element 1 |
| 2 | 49.348 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 49.348 | 6.787 | 1.60311 / 60.74 | element 3 |
| 4 | -712.296 | 0.1 | air |  |
| 5 | 35.459 | 3.967 | 1.4931 / 83.58 | element 4 |
| 6 | 74.524 | d6 | air |  |
| 7 | 46.57 | 0.85 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 10.755 | 4.53 | air |  |
| 9 | -27.774 | 0.85 | 1.7545 / 51.57 | element 6 |
| 10 | 46.989 | 0.1 | air |  |
| 11 | 24.01 | 2.281 | 1.8335 / 21 | element 7 |
| 12 | -90.639 | 2.743 | air |  |
| 13 | -17.051 | 0.85 | 1.7545 / 51.57 | element 8 |
| 14 | -43.623 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 21.24 | 3.209 | 1.51823 / 58.96 | element 9 |
| 17 | -44.629 | 0.891 | air |  |
| 18 | 23.33 | 4.839 | 1.48749 / 70.44 | element 10 |
| 19 | -36.872 | 1.199 | air |  |
| 20 | -20.796 | 0.85 | 1.84666 / 23.82 | element 11 |
| 21 | 270.86 | d21 | air | asphere |
| 22 | 23.066 | 3.862 | 1.51742 / 52.15 | element 12 |
| 23 | -18.159 | 1.524 | air |  |
| 24 | -35.189 | 0.85 | 1.76743 / 49.48 | element 13, asphere |
| 25 | 26.402 | 3.487 | air | asphere |
| 26 | 48.817 | 1.623 | 1.67339 / 29.25 | element 14 |
| 27 | -167.772 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.4355027E-06 | 3.7073814E-08 | -1.429896E-09 | 1.3373838E-11 | -4.1256179E-14 |
| 21 | 0 | 1.0880422E-05 | 8.7297423E-08 | -4.620411E-10 | -1.6402917E-11 | 3.0793032E-13 |
| 24 | 0 | -6.9215309E-06 | -1.8251333E-06 | 6.5109565E-08 | -1.6403658E-09 | 1.5287778E-11 |
| 25 | 0 | 6.9987925E-05 | -1.5500116E-06 | 5.3872257E-08 | -1.2642621E-09 | 1.1335431E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 6 in text.md |
| f_3 | focal length | position 3 | 155.4 | mm | 0.622 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- A4 of surface 21 is printed as 0.10880422 x 10^-5; used here is 10^-4. With the printed power the
  picture at the long end is blurred a hundred times more, and the sister examples 1 to 4 have 10^-4
  too.
- The table was read by an AI from the text of the patent and traced before it was taken.
