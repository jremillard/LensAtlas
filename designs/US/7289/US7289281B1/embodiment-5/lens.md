# Zoom projection lens, 13 elements, 21.13 to 31.31 mm, f/2.05 to 2.69

- lens: US7289281B1/embodiment-5
- source: US7289281B1
- example: Numerical embodiment 5 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 21.13 to 31.31
- f_number: 2.05 to 2.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 21.13 to 31.31 mm at f/2.05 to 2.69.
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

| position | focal length | object distance | F-number | d8 | d14 | d17 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 21.13 | 2100 | 2.05 | 25.32 | 5.27 | 11.62 | 0.6 | 9.165051 |
| 2 | 31.31 | 2100 | 2.69 | 1.93 | 14.05 | 5.38 | 21.45 | 9.150134 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.68 | 2.55 | 1.67003 / 47.2 | element 1 |
| 2 | 26.87 | 6.95 | air |  |
| 3 | 58.9 | 4 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 28.21 | 14.39 | air | asphere |
| 5 | -41.16 | 1.9 | 1.48749 / 70.2 | element 3 |
| 6 | 70.17 | 4.61 | air |  |
| 7 | 114.57 | 5.9 | 1.834 / 37.2 | element 4 |
| 8 | -87.63 | d8 | air |  |
| 9 | 58.84 | 7.68 | 1.834 / 37.2 | element 5 |
| 10 | -61.52 | 1.55 | 1.84666 / 23.8 | element 6 |
| 11 | -580.42 | 21.32 | air |  |
| 12 | 63.34 | 2.83 | 1.51742 / 52.4 | element 7 |
| 13 | -1146.18 | 2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 43.46 | 4.09 | 1.49699 / 81.5 | element 8 |
| 16 | -24.99 | 1 | 1.60342 / 38 | element 9 |
| 17 | 34.61 | d17 | air |  |
| 18 | -26.07 | 1.25 | 1.84666 / 23.8 | element 10 |
| 19 | -348.51 | 1.21 | air |  |
| 20 | 77.86 | 9.77 | 1.49699 / 81.5 | element 11 |
| 21 | -27.01 | 0.15 | air |  |
| 22 | 1560.18 | 4 | 1.52996 / 55.8 | element 12, asphere |
| 23 | -90.84 | d23 | air | asphere |
| 24 | 98.42 | 5.04 | 1.80518 / 25.4 | element 13 |
| 25 | -108.52 | 2 | air |  |
| 26 | infinity | 29.6 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.866 | 5.002E-06 | -2.162E-09 | -1.963E-11 | 4.982E-14 | -4.23E-17 |
| 4 | 0 | 5.07E-07 | -4.014E-09 | -5.19E-11 | 1.253E-13 | -1.39E-16 |
| 22 | 0 | -1.556E-05 | 1.796E-10 | -1.64E-10 | 4.447E-13 | -4.266E-16 |
| 23 | 16.63 | -5.252E-06 | 3.578E-09 | -1.034E-10 | 2.675E-13 | -1.308E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.13 | mm | 0.0845 | printed | Numerical embodiment 5 in text.md |
| f_2 | focal length | position 2 | 31.31 | mm | 0.125 | printed | Numerical embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table prints the index 1.52996 / 55.8 in the row of surface 2; it belongs to surface 3, the
  aspheric plastic lens. Only then the focal lengths come out.
- The table of the aspheric terms names surfaces 20 and 21, but the stars in the lens table are at
  22 and 23. Only with the terms at 22 and 23 the rays are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
