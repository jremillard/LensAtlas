# Projection lens, 11 elements, 16.69 mm, f/2.2

- lens: US7433130B2/embodiment-4
- source: US7433130B2
- example: Numerical Embodiment 4 in text.md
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
| 1 | 30.29 | 1.6 | 1.744 / 44.8 | element 1 |
| 2 | 17.02 | 9.91 | air |  |
| 3 | -72.76 | 2.5 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 24.34 | 17.1 | air | asphere |
| 5 | -51925.77 | 5.32 | 1.62588 / 35.7 | element 3 |
| 6 | -47.06 | 31.58 | air |  |
| 7 | 46.69 | 3.55 | 1.66998 / 39.3 | element 4 |
| 8 | 213.8 | 29.25 | air |  |
| 9 | 32.05 | 2.45 | 1.48749 / 70.2 | element 5 |
| 10 | 82.78 | 7 | air |  |
| 11 | infinity | 3.99 | air | stop |
| 12 | 4790.18 | 1 | 1.834 / 37.2 | element 6 |
| 13 | 18.45 | 5.06 | 1.48749 / 70.2 | element 7 |
| 14 | -33.27 | 2.71 | air |  |
| 15 | -17.98 | 1.1 | 1.834 / 37.2 | element 8 |
| 16 | 45.1 | 5.19 | 1.48749 / 70.2 | element 9 |
| 17 | -26.39 | 0.44 | air |  |
| 18 | 103.08 | 7.55 | 1.48749 / 70.2 | element 10 |
| 19 | -22.83 | 5.96 | air |  |
| 20 | 175.98 | 2.75 | 1.80518 / 25.4 | element 11 |
| 21 | -98.28 | 2 | air |  |
| 22 | infinity | 27.24 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 24 | infinity | 12.87095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 3.325E-06 | -1.072E-07 | 9.28E-10 | -4.416E-12 | 7.875E-15 |
| 4 | -4.329 | 1.074E-05 | -1.779E-07 | 1.11E-09 | -4.812E-12 | 8.364E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.69 | mm | 0.0668 | printed | Numerical Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- This is a zoom lens; only the wide end is given here. With the printed spaces of the long end
  neither the focal length nor the image place comes out, and the sum of the spaces differs from the
  wide end, so at least two of these numbers are misprints. The page image is needed.
- The table was read by an AI from the text of the patent and traced before it was taken.
