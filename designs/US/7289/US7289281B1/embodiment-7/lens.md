# Zoom projection lens, 13 elements, 21.12 to 31.33 mm, f/2.05 to 2.31

- lens: US7289281B1/embodiment-7
- source: US7289281B1
- example: Numerical embodiment 7 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 21.12 to 31.33
- f_number: 2.05 to 2.31
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 21.12 to 31.33 mm at f/2.05 to 2.31.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 21.12 | 2100 | 2.05 | 28.39 | 2 | 0.6 | 9.083785 |
| 2 | 31.33 | 2103.06 | 2.31 | 1.95 | 5.87 | 20.11 | 9.086703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.34 | 2.55 | 1.65844 / 50.9 | element 1 |
| 2 | 27.01 | 6.9 | air |  |
| 3 | 60.54 | 4 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 28.71 | 14.21 | air | asphere |
| 5 | -44.6 | 1.9 | 1.48749 / 70.2 | element 3 |
| 6 | 63.06 | 4.91 | air |  |
| 7 | 99.19 | 6.48 | 1.834 / 37.2 | element 4 |
| 8 | -94.95 | d8 | air |  |
| 9 | 69.85 | 7.39 | 1.834 / 37.2 | element 5 |
| 10 | -60.11 | 1.55 | 1.84666 / 23.8 | element 6 |
| 11 | -357.19 | 22.62 | air |  |
| 12 | 50.17 | 3.96 | 1.48749 / 70.2 | element 7 |
| 13 | -114.02 | 2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -342.59 | 2.81 | 1.49699 / 81.5 | element 8 |
| 16 | -27.39 | 1 | 1.60342 / 38 | element 9 |
| 17 | 75.95 | 19.63 | air |  |
| 18 | -27.26 | 1.25 | 1.76182 / 26.5 | element 10 |
| 19 | 1405.73 | 0.15 | air |  |
| 20 | 59.41 | 10.11 | 1.49699 / 81.5 | element 11 |
| 21 | -26.61 | 0.6 | air |  |
| 22 | 1961.59 | 4 | 1.52996 / 55.8 | element 12, asphere |
| 23 | -133.3 | d23 | air | asphere |
| 24 | 99.77 | 4.6 | 1.80518 / 25.4 | element 13 |
| 25 | -135.46 | 2 | air |  |
| 26 | infinity | 29.6 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.866 | 6.953E-06 | -6.237E-09 | -1.736E-11 | 5.577E-14 | -4.693E-17 |
| 4 | 0 | 2.596E-06 | -8.452E-09 | -5.571E-11 | 1.564E-13 | -1.675E-16 |
| 22 | 0 | -2.575E-05 | -1.74E-08 | -1.603E-10 | 4.215E-13 | -8.473E-17 |
| 23 | 33.4 | -1.47E-05 | -8.537E-09 | -1.054E-10 | 3.817E-13 | -1.843E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.12 | mm | 0.09 | printed | Numerical embodiment 7 in text.md |
| f_2 | focal length | position 2 | 31.33 | mm | 0.125 | printed | Numerical embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The calculated focal lengths are 0.3 % longer than the printed ones. All other checks agree, so
  the table is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
