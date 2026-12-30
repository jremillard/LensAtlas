# Zoom lens, 6 elements, 28.84 to 77.6 mm, f/4.9 to 13.1

- lens: US6781769B2/embodiment-1
- source: US6781769B2
- example: Numerical data 1, First Embodiment in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 77.6
- f_number: 4.9 to 13.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 6
elements and 5 aspheric surfaces. The focal length is 28.84 to 77.6 mm at f/4.9 to 13.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 28.84 | 4.9 | 2.98 | 10.7 | 6.510187 |
| 2 | 52.9 | 8.9 | 4 | 4.4 | 28.62066 |
| 3 | 77.6 | 13.1 | 2.48 | 2 | 51.30115 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.5 | 2 | 1.52542 / 55.78 | element 1 |
| 2 | -34.959 | d2 | air | asphere |
| 3 | -51.527 | 2 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -136.595 | 0.33 | air | asphere |
| 5 | -1800.977 | 4.25 | 1.51633 / 64.14 | element 3 |
| 6 | -7.175 | 1.66 | 1.7847 / 26.29 | element 4 |
| 7 | -9.112 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -104.071 | 2.53 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -46.732 | 4.291 | air | asphere |
| 11 | -9.2 | 1.5 | 1.7725 / 49.6 | element 6 |
| 12 | -35.103 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.0636E-05 | -8.9256E-07 | 5.2008E-09 | -2.3064E-12 |
| 3 | 0 | -3.0807E-04 | -6.3835E-06 | 1.6229E-07 | -1.9954E-09 |
| 4 | 0 | -6.7946E-05 | -2.7308E-06 | 1.8182E-07 | 0 |
| 9 | 0 | 1.9687E-04 | -8.7015E-07 | -1.4544E-08 | 3.7282E-10 |
| 10 | 0 | 9.5491E-05 | 6.2519E-07 | -5.3296E-08 | 5.2849E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | Numerical data 1, First Embodiment in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | Numerical data 1, First Embodiment in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Numerical data 1, First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
