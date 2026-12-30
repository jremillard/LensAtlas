# Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8

- lens: US6081385A/embodiment-1
- source: US6081385A
- example: TABLE 1 in text.md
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
| 1 | 22.75 | 4.6 | 1.3 | 15.023 | 4.975 | 32.9972 |
| 2 | 60 | 5.22 | 20.851 | 7.869 | 1.509 | 49.06188 |
| 3 | 155.4 | 5.8 | 33.939 | 1.2 | 0.7 | 63.44394 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.568 | 0.85 | 1.8335 / 21 | element 1 |
| 2 | 49.103 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 49.103 | 6.832 | 1.60311 / 60.74 | element 3 |
| 4 | -742.782 | 0.1 | air |  |
| 5 | 36.14 | 4.004 | 1.4931 / 83.58 | element 4 |
| 6 | 78.445 | d6 | air |  |
| 7 | 63.075 | 0.85 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 10.845 | 4.368 | air |  |
| 9 | -29.83 | 0.85 | 1.7545 / 51.57 | element 6 |
| 10 | 45.558 | 0.1 | air |  |
| 11 | 23.778 | 2.289 | 1.8335 / 21 | element 7 |
| 12 | -98.341 | 3.039 | air |  |
| 13 | -18.837 | 0.85 | 1.7545 / 51.57 | element 8 |
| 14 | -48.517 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 21.882 | 2.646 | 1.51823 / 58.96 | element 9 |
| 17 | -51.514 | 0.1 | air |  |
| 18 | 18.481 | 6.29 | 1.48749 / 70.44 | element 10 |
| 19 | -115.253 | 0.298 | air |  |
| 20 | -45.228 | 0.85 | 1.84666 / 23.82 | element 11 |
| 21 | 42.654 | d21 | air | asphere |
| 22 | 19.223 | 3.007 | 1.51742 / 52.15 | element 12 |
| 23 | -20.911 | 0.424 | air |  |
| 24 | -112.331 | 0.85 | 1.76743 / 49.48 | element 13, asphere |
| 25 | 21.983 | 5.719 | air | asphere |
| 26 | 45.478 | 1.277 | 1.67339 / 29.25 | element 14 |
| 27 | 123.643 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 5.3919477E-06 | 1.297748E-08 | -9.278502E-10 | 9.0916534E-12 | -3.0151659E-14 |
| 21 | 0 | 3.0616607E-05 | 4.0057328E-09 | 1.8051696E-09 | -1.7647138E-11 | 3.7134339E-14 |
| 24 | 0 | -5.2277831E-06 | -1.9537092E-06 | 7.023134E-08 | -1.5680965E-09 | 1.3290194E-11 |
| 25 | 0 | 6.4498729E-05 | -1.3743911E-06 | 5.3064396E-08 | -1.2302255E-09 | 1.0915068E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 155.4 | mm | 0.622 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
