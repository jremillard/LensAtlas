# Zoom lens, 7 elements, 28.86 to 96.87 mm, f/5.8 to 12

- lens: US6701072B2/embodiment-6
- source: US6701072B2
- example: Numerical Data 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 96.87
- f_number: 5.8 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.86 to 96.87 mm at f/5.8 to 12. The table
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

| position | focal length | F-number | d4 | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.86 | 5.8 | 4.19 | 9.53 | 6.789376 |
| 2 | 52.81 | 8 | 10.55 | 5.19 | 22.30121 |
| 3 | 96.87 | 12 | 14.63 | 2.39 | 50.23447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.8 | 1.18 | 1.85415 / 23.78 | element 1 |
| 2 | -107.3772 | 0.15 | air |  |
| 3 | 21.4077 | 2.6873 | 1.51952 / 52.43 | element 2 |
| 4 | -106.9403 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | -13.04 | 1.8 | 1.81028 / 40.92 | element 3, asphere |
| 7 | -324.8862 | 4.2929 | 1.55069 / 45.79 | element 4 |
| 8 | -12.5111 | 0.22 | air |  |
| 9 | 54.5595 | 3 | 1.48898 / 70.23 | element 5 |
| 10 | -13.1439 | d10 | air |  |
| 11 | -26.1 | 2.5 | 1.52745 / 55.78 | element 6, asphere |
| 12 | -34.8496 | 3.4945 | air |  |
| 13 | -11.6221 | 1.55 | 1.77582 / 49.6 | element 7 |
| 14 | -120.4014 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.6232E-04 | -2.365E-06 | 7.9432E-08 | -7.0944E-09 |
| 11 | -0.9862 | 7.413E-05 | 3.3125E-07 | -3.6218E-09 | 3.6949E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | Numerical Data 6 in text.md |
| f_2 | focal length | position 2 | 52.81 | mm | 0.211 | printed | Numerical Data 6 in text.md |
| f_3 | focal length | position 3 | 96.87 | mm | 0.387 | printed | Numerical Data 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
