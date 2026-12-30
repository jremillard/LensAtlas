# Zoom lens, 7 elements, 28.97 to 96.6 mm, f/4.7 to 12.4

- lens: US6701072B2/embodiment-4
- source: US6701072B2
- example: Numerical Data 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 96.6
- f_number: 4.7 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.97 to 96.6 mm at f/4.7 to 12.4. The table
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
| 1 | 28.97 | 4.7 | 4.75 | 10.27 | 6.626669 |
| 2 | 54.8 | 8 | 10.58 | 5.01 | 24.2862 |
| 3 | 96.6 | 12.4 | 16.47 | 1.82 | 49.1818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.7754 | 1.8898 | 1.84666 / 23.78 | element 1 |
| 2 | -52.7649 | 0.2006 | air |  |
| 3 | 25.5121 | 2.9282 | 1.51633 / 64.14 | element 2 |
| 4 | -64.0326 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.5273 | 3.0241 | 1.7432 / 49.34 | element 3 |
| 7 | -128.7316 | 0.1 | air |  |
| 8 | 25.8886 | 2.7963 | 1.51742 / 52.43 | element 4 |
| 9 | -18.6305 | 0.2631 | air |  |
| 10 | -180.6129 | 2.712 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -13.5683 | d11 | air |  |
| 12 | -23.9631 | 2.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -22.2286 | 2.7767 | air |  |
| 14 | -11.9621 | 1.6 | 1.79952 / 42.22 | element 7 |
| 15 | -196.5289 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.308E-04 | -3.38E-07 | -5.957E-09 | 2.6706E-10 |
| 12 | 0 | 7.9894E-05 | 6.1048E-07 | -6.2957E-09 | 4.2811E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Numerical Data 4 in text.md |
| f_2 | focal length | position 2 | 54.8 | mm | 0.219 | printed | Numerical Data 4 in text.md |
| f_3 | focal length | position 3 | 96.6 | mm | 0.386 | printed | Numerical Data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
