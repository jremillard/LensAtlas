# Zoom projection lens, 12 elements, 16.74 to 24.8 mm, f/1.85 to 2.32

- lens: US7545578B2/example-5
- source: US7545578B2
- example: Numerical Example 5 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.74 to 24.8
- f_number: 1.85 to 2.32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.74 to 24.8 mm at f/1.85 to 2.32.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d11 | d13 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2100 | 1.85 | 45.28 | 1 | 2.98 | 1.98 | 9.157621 |
| 2 | 24.8 | 2100 | 2.32 | 16.72 | 4.25 | 6.7 | 23.57 | 9.165009 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.56 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 21.82 | 6.89 | air |  |
| 3 | 166.43 | 3 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 35.72 | 11.71 | air | asphere |
| 5 | -28.9 | 1.6 | 1.48749 / 70.2 | element 3 |
| 6 | 58.39 | 4.22 | air |  |
| 7 | 153.32 | 5.56 | 1.834 / 37.2 | element 4 |
| 8 | -53.07 | d8 | air |  |
| 9 | 45.25 | 4.3 | 1.6968 / 55.5 | element 5 |
| 10 | -850.27 | 27.2 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 63.68 | 1.99 | 1.51633 / 64.1 | element 6 |
| 13 | -5116.25 | d13 | air |  |
| 14 | -47.54 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 21.53 | 5.97 | 1.48749 / 70.2 | element 8 |
| 16 | -22.4 | 2.8 | air |  |
| 17 | -17.43 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | -172.76 | 4.28 | 1.48749 / 70.2 | element 10 |
| 19 | -21.72 | 4.16 | air |  |
| 20 | 572.64 | 7.36 | 1.48749 / 70.2 | element 11 |
| 21 | -26.13 | d21 | air |  |
| 22 | 46.4 | 3.43 | 1.72151 / 29.2 | element 12 |
| 23 | 271.81 | 2 | air |  |
| 24 | infinity | 28 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 5.198E-05 | -1.738E-07 | 5.671E-10 | -1.123E-12 | 1.127E-15 |
| 4 | -4.329 | 5.904E-05 | -1.937E-07 | 5.736E-10 | -1.251E-12 | 1.377E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 24.8 | mm | 0.0992 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The stars of the lens table are at surfaces 1 and 2, but the aspheric terms are printed for
  surfaces 3 and 4, the plastic lens. With the terms at 3 and 4 the rays are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
