# Projection lens, 13 elements, 7.42 mm, f/2.35

- lens: US7924508B2/example-1
- source: US7924508B2
- example: Example (Tables 1 and 2) in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.42
- f_number: 2.35
- half_field_deg: 54.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hon Hai for a projector. The rows run from the screen side to the display. It
has 13 elements and 2 aspheric surfaces. The focal length is 7.42 mm at f/2.35, with a half field of
54.9 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.568 | 5 | 1.525 / 55.951 | element 1, asphere |
| 2 | 52.506 | 4.91 | air | asphere |
| 3 | 60.66 | 4 | 1.62 / 36.259 | element 2 |
| 4 | 31.395 | 13.14 | air |  |
| 5 | 58.75 | 3.5 | 1.589 / 61.253 | element 3 |
| 6 | 23.883 | 19.08 | air |  |
| 7 | 68.864 | 3 | 1.589 / 61.253 | element 4 |
| 8 | 18.876 | 9.81 | air |  |
| 9 | -28.726 | 2.2 | 1.497 / 81.608 | element 5 |
| 10 | 55.919 | 2.33 | air |  |
| 11 | -1471.65 | 5.32 | 1.762 / 26.609 | element 6 |
| 12 | -43.622 | 1.23 | air |  |
| 13 | 33.492 | 9.11 | 1.569 / 56.044 | element 7 |
| 14 | -64.372 | 22.67 | air |  |
| 15 | infinity | 0.42 | air | stop |
| 16 | 40.486 | 3.55 | 1.569 / 56.044 | element 8 |
| 17 | -14.063 | 1.2 | 1.883 / 40.805 | element 9 |
| 18 | 15.197 | 9 | 1.569 / 56.044 | element 10 |
| 19 | -39.378 | 0.36 | air |  |
| 20 | 124.773 | 1.2 | 1.804 / 46.503 | element 11 |
| 21 | 24.776 | 3.15 | 1.497 / 81.608 | element 12 |
| 22 | -47.457 | 0.1 | air |  |
| 23 | 51.78 | 3.68 | 1.497 / 81.608 | element 13 |
| 24 | -20.293 | 29.8275 | air |  |
| 25 | infinity | 1.05 | 1.507 / 63.38 | glass block or cover glass |
| 26 | infinity | 1.14594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.01E-06 | -3.09E-09 | 9.66E-13 | 3.41E-17 | -4.61E-20 | -2.72E-23 | 1.11E-26 |
| 2 | 0 | 3.8E-06 | -2.49E-09 | 2.6E-14 | -3.53E-16 | 3.39E-19 | -4.05E-23 | -1.12E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.42 | mm | 0.0297 | printed | Example (Tables 1 and 2) in text.md |
| f_1_10 | focal length of surfaces 1 to 10 alone |  | -6.35 | mm | 0.0254 | printed | Example in text.md |
| f_16_24 | focal length of surfaces 16 to 24 alone |  | 29.45 | mm | 0.118 | printed | Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices are printed with three decimals only.
- The stop is counted as a surface of its own: S15 of the patent is surface 16 here.
- The printed last space of 1.1 mm is confirmed.
- The table was read by an AI from the text of the patent and traced before it was taken.
