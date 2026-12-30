# Zoom lens, 14 elements, 22.75 to 155.17 mm, f/4.6 to 5.8

- lens: US6081385A/embodiment-4
- source: US6081385A
- example: TABLE 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.75 to 155.17
- f_number: 4.6 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system design and production method". It
has 14 elements and 5 aspheric surfaces. The focal length is 22.75 to 155.17 mm at f/4.6 to 5.8. The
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
| 1 | 22.75 | 4.6 | 1.3 | 15.077 | 5.061 | 32.9999 |
| 2 | 59.93 | 5.22 | 20.638 | 7.879 | 1.508 | 49.30721 |
| 3 | 155.17 | 5.8 | 34.123 | 1.2 | 0.7 | 62.27533 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.851 | 0.85 | 1.8335 / 21 | element 1 |
| 2 | 48.826 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 48.826 | 6.731 | 1.60311 / 60.74 | element 3 |
| 4 | -743.052 | 0.1 | air |  |
| 5 | 36.142 | 3.894 | 1.4931 / 83.58 | element 4 |
| 6 | 77.414 | d6 | air |  |
| 7 | 62.17 | 0.85 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 11.086 | 4.431 | air |  |
| 9 | -29.539 | 0.85 | 1.7545 / 51.57 | element 6 |
| 10 | 45.461 | 0.1 | air |  |
| 11 | 24.289 | 2.344 | 1.8335 / 21 | element 7 |
| 12 | -87.444 | 3.182 | air |  |
| 13 | -19.038 | 0.85 | 1.7545 / 51.57 | element 8 |
| 14 | -53.952 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 22.055 | 2.988 | 1.51823 / 58.96 | element 9 |
| 17 | -44.073 | 0.1 | air |  |
| 18 | 19.991 | 5.297 | 1.48749 / 70.44 | element 10 |
| 19 | -64.818 | 0.984 | air |  |
| 20 | -30.83 | 0.85 | 1.84666 / 23.82 | element 11 |
| 21 | 59.733 | d21 | air | asphere |
| 22 | 18.29 | 3.059 | 1.51742 / 52.15 | element 12, asphere |
| 23 | -22.116 | 0.881 | air |  |
| 24 | -99.846 | 0.85 | 1.76743 / 49.48 | element 13, asphere |
| 25 | 19.53 | 4.796 | air | asphere |
| 26 | 44.719 | 1.465 | 1.67339 / 29.25 | element 14 |
| 27 | 469.62 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 3.6769989E-06 | 4.1248601E-08 | -1.4463614E-09 | 1.3336293E-11 | -4.2968679E-14 |
| 21 | 0 | 2.4207157E-05 | -4.836184E-08 | 5.9586676E-10 | 1.1850291E-11 | -8.304927E-14 |
| 22 | 0 | 3.8207372E-06 | -1.4625447E-07 | 6.1670087E-10 | 3.2098242E-11 | 2.0509427E-13 |
| 24 | 0 | -5.06031E-06 | -1.9631458E-06 | 6.8324345E-08 | -1.6425773E-09 | 1.3554701E-11 |
| 25 | 0 | 6.6529459E-05 | -1.4010843E-06 | 4.9766763E-08 | -1.2822056E-09 | 1.1654932E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE 4 in text.md |
| f_2 | focal length | position 2 | 59.93 | mm | 0.24 | printed | TABLE 4 in text.md |
| f_3 | focal length | position 3 | 155.17 | mm | 0.621 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
