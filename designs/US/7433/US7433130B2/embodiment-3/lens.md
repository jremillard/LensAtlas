# Projection lens, 11 elements, 16.69 mm, f/2.2

- lens: US7433130B2/embodiment-3
- source: US7433130B2
- example: Numerical Embodiment 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.69
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon for a projector. The rows run from the screen side to the display. It has
11 elements and 2 aspheric surfaces. The focal length is 16.69 mm at f/2.2. The last block of glass
stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2100 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.63 | 1.6 | 1.744 / 44.8 | element 1 |
| 2 | 17.33 | 10.03 | air |  |
| 3 | -50.59 | 2.5 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 25.79 | 11.13 | air | asphere |
| 5 | 705.99 | 5.74 | 1.62588 / 35.7 | element 3 |
| 6 | -40.55 | 47.93 | air |  |
| 7 | 47.45 | 3.84 | 1.53172 / 48.8 | element 4 |
| 8 | -1151.27 | 19.27 | air |  |
| 9 | 29.49 | 2.71 | 1.51823 / 58.9 | element 5 |
| 10 | 72.63 | 2.25 | air |  |
| 11 | infinity | 12.69 | air | stop |
| 12 | -332.96 | 1 | 1.834 / 37.2 | element 6 |
| 13 | 17.25 | 5.4 | 1.48749 / 70.2 | element 7 |
| 14 | -27.08 | 2.43 | air |  |
| 15 | -17.91 | 1.1 | 1.834 / 37.2 | element 8 |
| 16 | 42.3 | 4.88 | 1.48749 / 70.2 | element 9 |
| 17 | -32.19 | 0.6 | air |  |
| 18 | 103.58 | 7.59 | 1.48749 / 70.2 | element 10 |
| 19 | -22.02 | 0.6 | air |  |
| 20 | 91.73 | 2.72 | 1.80518 / 25.4 | element 11 |
| 21 | -178.03 | 2 | air |  |
| 22 | infinity | 27.24 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 24 | infinity | 12.87913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 1.966E-06 | -1.133E-07 | 1.078E-09 | -5.355E-12 | 9.792E-15 |
| 4 | -4.329 | 3.949E-06 | -1.434E-07 | 1.056E-09 | -4.834E-12 | 8.662E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.69 | mm | 0.0668 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- This is a zoom lens; only the wide end is given here. With the printed spaces of the long end
  neither the focal length nor the image place comes out, and the sum of the spaces differs from the
  wide end, so at least two of these numbers are misprints. The page image is needed.
- The table was read by an AI from the text of the patent and traced before it was taken.
