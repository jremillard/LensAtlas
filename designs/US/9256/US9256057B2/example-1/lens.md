# Projection lens, 12 elements, 16.37 mm, f/2.5

- lens: US9256057B2/example-1
- source: US9256057B2
- example: Example 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.37
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Projection lens". It has 12
elements with 2 aspheric surfaces. The focal length is 16.37 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.5887 | 2.768826 | 1.541 / 47.22 |  |
| 2 | -189.5823 | 0.1 | air |  |
| 3 | 47.71453 | 1.8 | 1.713 / 53.86 |  |
| 4 | 19.27645 | 5.088189 | air |  |
| 5 | -144.819 | 1.8 | 1.516 / 64.14 |  |
| 6 | 25.97957 | 4.772428 | air |  |
| 7 | -30.99031 | 1.2 | 1.678 / 55.34 |  |
| 8 | 59.44151 | 6.658378 | air |  |
| 9 | -453.8342 | 4.031445 | 1.743 / 49.37 |  |
| 10 | -28.59665 | 0.1 | air |  |
| 11 | 28.27968 | 3.697535 | 1.723 / 37.96 |  |
| 12 | 170.7409 | 25.39199 | air |  |
| 13 | infinity | 3.571922 | air | stop |
| 14 | 77.42437 | 2.446734 | 1.515 / 63.86 | asphere |
| 15 | -25.92515 | 0.1112149 | air | asphere |
| 16 | 169.3135 | 4.156581 | 1.516 / 64.14 |  |
| 17 | -9.841256 | 0.6 | 1.785 / 26.29 |  |
| 18 | 42.80969 | 2.762201 | air |  |
| 19 | -27.1192 | 0.8 | 1.7 / 30.13 |  |
| 20 | 27.11901 | 6.498499 | 1.497 / 81.55 |  |
| 21 | -19.36485 | 0.1 | air |  |
| 22 | 188.5254 | 6.544058 | 1.847 / 23.78 |  |
| 23 | -23.23343 | 1 | air |  |
| 24 | infinity | 20 | 1.516 / 64.14 | plane plate |
| 25 | infinity | 16 | 1.589 / 61.27 | plane plate |
| 26 | infinity | 0.65 | 1.488 / 70.24 | plane plate |
| 27 | infinity | 4.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 2.6E-05 | -1.32E-07 | -2.44E-09 | 2.4E-10 |
| 15 | 4.015223 | 7.11E-05 | 1.31E-07 | -2.09E-08 | 5.66E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.37 | mm | 0.0655 | printed | Tables 1 and 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the spaces of the table add up to 125, not to the printed total length of 127.
  The missing 2 mm belong behind the last lens, where only the display distance shows them: it is
  4.35 here instead of 2.35. With it the lens is sharp for a screen about 1.6 m away.
- The table was read by an AI from the text of the patent and traced before it was taken.
