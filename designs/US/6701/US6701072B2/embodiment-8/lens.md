# Zoom lens, 7 elements, 28.97 to 96.6 mm, f/4.7 to 10.8

- lens: US6701072B2/embodiment-8
- source: US6701072B2
- example: Numerical Data 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 96.6
- f_number: 4.7 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 3 aspheric surfaces. The focal length is 28.97 to 96.6 mm at f/4.7 to 10.8. The table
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
| 1 | 28.97 | 4.7 | 4.74 | 10.27 | 6.634336 |
| 2 | 54.8 | 8 | 10.58 | 5.01 | 24.29411 |
| 3 | 96.6 | 10.8 | 16.47 | 1.82 | 49.18897 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.7768 | 1.8899 | 1.84666 / 23.78 | element 1 |
| 2 | -52.7651 | 0.2019 | air |  |
| 3 | 25.5153 | 2.9286 | 1.51633 / 64.14 | element 2 |
| 4 | -64.042 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.5278 | 3.0241 | 1.7432 / 49.34 | element 3 |
| 7 | -128.7452 | 0.1 | air |  |
| 8 | 25.893 | 2.7924 | 1.51742 / 52.43 | element 4 |
| 9 | -18.6314 | 0.256 | air |  |
| 10 | -180.6186 | 2.7139 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -13.5685 | d11 | air | asphere |
| 12 | -23.9637 | 2.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -22.2265 | 2.7767 | air |  |
| 14 | -11.9631 | 1.6 | 1.79952 / 42.22 | element 7 |
| 15 | -196.1132 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.0799E-04 | -1.6005E-06 | 3.4452E-08 | -3.938E-10 |
| 11 | 0 | 2.2203E-05 | -5.8143E-07 | 1.6619E-09 | 7.1387E-11 |
| 12 | 0 | 8.8451E-05 | -3.9424E-07 | -3.8883E-09 | 3.1943E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Numerical Data 8 in text.md |
| f_2 | focal length | position 2 | 54.8 | mm | 0.219 | printed | Numerical Data 8 in text.md |
| f_3 | focal length | position 3 | 96.6 | mm | 0.386 | printed | Numerical Data 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
