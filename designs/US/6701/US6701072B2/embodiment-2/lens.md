# Zoom lens, 7 elements, 28.96 to 100.33 mm, f/4.7 to 12.4

- lens: US6701072B2/embodiment-2
- source: US6701072B2
- example: Numerical Data 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.96 to 100.33
- f_number: 4.7 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.96 to 100.33 mm at f/4.7 to 12.4. The table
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
| 1 | 28.96 | 4.7 | 4.45 | 10.31 | 6.604359 |
| 2 | 54.9 | 8.1 | 10.22 | 5.11 | 24.3425 |
| 3 | 100.33 | 12.4 | 16.94 | 1.76 | 50.71795 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.0482 | 2.1001 | 1.84666 / 23.78 | element 1 |
| 2 | -51.3356 | 0.3098 | air |  |
| 3 | 26.3085 | 2.7899 | 1.51633 / 64.14 | element 2 |
| 4 | -59.0919 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.4998 | 2.7278 | 1.7432 / 49.34 | element 3 |
| 7 | -151.6003 | 0.1041 | air |  |
| 8 | 26.0792 | 2.8927 | 1.51742 / 52.43 | element 4 |
| 9 | -18.7805 | 0.2668 | air |  |
| 10 | -248.2211 | 2.9286 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -13.4032 | d11 | air |  |
| 12 | -23.644 | 2.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -22.5766 | 2.9367 | air |  |
| 14 | -11.7428 | 1.6 | 1.79952 / 42.22 | element 7 |
| 15 | -151.5947 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.2744E-04 | -9.8834E-07 | 3.611E-08 | -6.2108E-10 |
| 12 | 0 | 7.7228E-05 | 7.3331E-07 | -7.4042E-09 | 5.1027E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.96 | mm | 0.116 | printed | Numerical Data 2 in text.md |
| f_2 | focal length | position 2 | 54.9 | mm | 0.22 | printed | Numerical Data 2 in text.md |
| f_3 | focal length | position 3 | 100.33 | mm | 0.401 | printed | Numerical Data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
