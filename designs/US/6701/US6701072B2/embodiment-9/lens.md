# Zoom lens, 7 elements, 28.97 to 96.6 mm, f/5.8 to 12

- lens: US6701072B2/embodiment-9
- source: US6701072B2
- example: Numerical Data 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 96.6
- f_number: 5.8 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 3 aspheric surfaces. The focal length is 28.97 to 96.6 mm at f/5.8 to 12. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 28.97 | 5.8 | 4.23 | 10.09 | 6.595599 |
| 2 | 54.8 | 8 | 10.14 | 4.56 | 24.57435 |
| 3 | 96.6 | 12 | 17.02 | 1.13 | 48.87975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.4901 | 1.6905 | 1.84666 / 23.78 | element 1 |
| 2 | -62.8039 | 0.7166 | air |  |
| 3 | 22.3757 | 2.8629 | 1.51633 / 64.14 | element 2 |
| 4 | -129.3448 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.6081 | 3.6275 | 1.741 / 52.64 | element 3 |
| 7 | -27.7487 | 0.1 | air |  |
| 8 | 36.7975 | 2.9192 | 1.51633 / 64.14 | element 4 |
| 9 | -21.8415 | 0.3602 | air |  |
| 10 | -55.1703 | 1.9131 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -14.931 | d11 | air |  |
| 12 | -25.8923 | 2.6158 | 1.5753 / 33.47 | element 6, asphere |
| 13 | -22.5722 | 2.8194 | air | asphere |
| 14 | -11.8128 | 1.4379 | 1.79952 / 42.22 | element 7 |
| 15 | -158.17 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.0208E-04 | 1.1125E-06 | -4.9781E-08 | 8.142E-10 |
| 12 | 0 | 6.8458E-05 | -9.4152E-07 | 1.4932E-08 | -2.8325E-11 |
| 13 | 0 | -1.525E-05 | -9.532E-07 | 8.6745E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Numerical Data 9 in text.md |
| f_2 | focal length | position 2 | 54.8 | mm | 0.219 | printed | Numerical Data 9 in text.md |
| f_3 | focal length | position 3 | 96.6 | mm | 0.386 | printed | Numerical Data 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
