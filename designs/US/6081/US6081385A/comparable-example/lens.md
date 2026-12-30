# Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8

- lens: US6081385A/comparable-example
- source: US6081385A
- example: TABLE 9 in text.md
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
has 14 elements and 3 aspheric surfaces. The focal length is 22.75 to 155.4 mm at f/4.6 to 5.8. The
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
| 1 | 22.75 | 4.6 | 1.3 | 14.735 | 4.8 | 33.13947 |
| 2 | 60 | 5.22 | 19.406 | 7.506 | 1.9 | 50.92668 |
| 3 | 155.4 | 5.8 | 33.552 | 1.2 | 0.7 | 63.6877 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.507 | 1.5 | 1.8335 / 21 | element 1 |
| 2 | 50.638 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 50.638 | 6.3 | 1.60311 / 60.74 | element 3 |
| 4 | -590.399 | 0.1 | air |  |
| 5 | 36.741 | 4.33 | 1.4931 / 83.58 | element 4 |
| 6 | 91.218 | d6 | air |  |
| 7 | 91.218 | 1.3 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 11.256 | 4.44 | air |  |
| 9 | -33.551 | 1 | 1.7545 / 51.57 | element 6 |
| 10 | 45.126 | 0.1 | air |  |
| 11 | 22.081 | 2.78 | 1.8335 / 21 | element 7 |
| 12 | -81.335 | 1.29 | air |  |
| 13 | -26.837 | 1 | 1.7545 / 51.57 | element 8 |
| 14 | 267.9 | d14 | air |  |
| 15 | infinity | 0.72 | air | stop |
| 16 | 19.552 | 3.7 | 1.51823 / 58.96 | element 9 |
| 17 | -70.651 | 0.1 | air |  |
| 18 | 20.75 | 4 | 1.48749 / 70.44 | element 10 |
| 19 | -30.525 | 1.35 | air |  |
| 20 | -19.354 | 1 | 1.84666 / 23.82 | element 11 |
| 21 | 266.334 | d21 | air |  |
| 22 | 25.488 | 4.24 | 1.51742 / 52.15 | element 12 |
| 23 | -18.13 | 1.6 | air |  |
| 24 | -31.725 | 1.4 | 1.76743 / 49.48 | element 13, asphere |
| 25 | 29.2 | 1.25 | air | asphere |
| 26 | 30.049 | 2.15 | 1.67339 / 29.25 | element 14 |
| 27 | 220.193 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -7.1639468E-07 | 5.2909389E-08 | -1.5444212E-09 | 1.4666388E-11 | -5.0346363E-14 |
| 24 | 0 | -1.2662318E-05 | -1.8371721E-06 | 6.4823035E-08 | -1.6739676E-09 | 1.5325296E-11 |
| 25 | 0 | 8.0098384E-05 | -1.4551791E-06 | 5.4084513E-08 | -1.2612528E-09 | 1.0743852E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE 9 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 9 in text.md |
| f_3 | focal length | position 3 | 155.4 | mm | 0.622 | printed | TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
