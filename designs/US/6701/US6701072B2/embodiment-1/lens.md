# Zoom lens, 7 elements, 28.97 to 96.61 mm, f/5.8 to 12

- lens: US6701072B2/embodiment-1
- source: US6701072B2
- example: Numerical Data 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 96.61
- f_number: 5.8 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.97 to 96.61 mm at f/5.8 to 12. The table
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
| 1 | 28.97 | 5.8 | 3.6 | 10.71 | 6.612219 |
| 2 | 54.9 | 8.5 | 9.23 | 5.43 | 24.7276 |
| 3 | 96.61 | 12 | 16.71 | 2.15 | 48.35124 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.1046 | 1.7194 | 1.84666 / 23.78 | element 1 |
| 2 | -43.0582 | 0.1648 | air |  |
| 3 | 30.5591 | 2.7695 | 1.51633 / 64.14 | element 2 |
| 4 | -45.8224 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.6219 | 2.1058 | 1.741 / 52.64 | element 3 |
| 7 | -820.5624 | 0.2 | air |  |
| 8 | 25.3615 | 3.2021 | 1.51823 / 58.9 | element 4 |
| 9 | -18.2603 | 0.4674 | air |  |
| 10 | -503.4798 | 2.9128 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -13.3757 | d11 | air |  |
| 12 | -21.8387 | 2.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -21.3079 | 3.1286 | air |  |
| 14 | -11.5619 | 1.4496 | 1.7859 / 44.2 | element 7 |
| 15 | -118.5199 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.1802E-04 | -1.3155E-06 | 4.6122E-08 | -8.399E-10 |
| 12 | 0 | 7.4366E-05 | 7.3536E-07 | -4.8394E-09 | 3.6179E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Numerical Data 1 in text.md |
| f_2 | focal length | position 2 | 54.9 | mm | 0.22 | printed | Numerical Data 1 in text.md |
| f_3 | focal length | position 3 | 96.61 | mm | 0.386 | printed | Numerical Data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
