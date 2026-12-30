# Zoom projection lens, 10 elements, 15.05 to 22.28 mm, f/1.95 to 2.54

- lens: US7433130B2/embodiment-1
- source: US7433130B2
- example: Numerical Embodiment 1 in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.05 to 22.28
- f_number: 1.95 to 2.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 10 elements and 2 aspheric surfaces. The focal length is 15.05 to 22.28 mm at f/1.95 to 2.54.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d4 | d6 | d9 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.05 | 1890 | 1.95 | 28.08 | 49.55 | 12.13 | 2.73 | 3.06 | 12.85739 |
| 2 | 22.28 | 1890 | 2.54 | 19.03 | 28.47 | 23.55 | 5.85 | 18.64 | 12.85747 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.64 | 3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 19.13 | 11.32 | air | asphere |
| 3 | -58.24 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 39.97 | d4 | air |  |
| 5 | 161.59 | 4.24 | 1.834 / 37.2 | element 3 |
| 6 | -89.08 | d6 | air |  |
| 7 | 39.24 | 3.41 | 1.57099 / 50.8 | element 4 |
| 8 | -1224.13 | 3.65 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 222.14 | 1 | 1.834 / 37.2 | element 5 |
| 11 | 18.81 | 5.64 | 1.48749 / 70.2 | element 6 |
| 12 | -35.48 | d12 | air |  |
| 13 | -18.89 | 1.2 | 1.834 / 37.2 | element 7 |
| 14 | 56.11 | 5.11 | 1.48749 / 70.2 | element 8 |
| 15 | -27.83 | 0.15 | air |  |
| 16 | 104.58 | 6.79 | 1.48749 / 70.2 | element 9 |
| 17 | -24.37 | d17 | air |  |
| 18 | 366.06 | 2.69 | 1.78472 / 25.7 | element 10 |
| 19 | -75.93 | 2 | air |  |
| 20 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 21 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.403E-05 | -1.119E-07 | 3.418E-10 | -5.654E-13 | 3.833E-16 |
| 2 | 0 | 1.995E-05 | -1.267E-07 | 1.463E-10 | 5.385E-13 | -2.316E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.05 | mm | 0.0602 | printed | Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.28 | mm | 0.0891 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
