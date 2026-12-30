# Projection lens, 12 elements, 16.37 mm, f/2.5

- lens: US9256057B2/example-2
- source: US9256057B2
- example: Example 2, in text.md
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
| 1 | 77.88278 | 3.39 | 1.626 / 35.70 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | 50.40875 | 1.8 | 1.589 / 61.14 |  |
| 4 | 17.52816 | 5.7 | air |  |
| 5 | infinity | 1.8 | 1.488 / 70.24 |  |
| 6 | 23.09288 | 4.87 | air |  |
| 7 | -41.2732 | 1.2 | 1.806 / 40.93 |  |
| 8 | 55.10397 | 6.33 | air |  |
| 9 | -213.807 | 4.03 | 1.581 / 40.75 |  |
| 10 | -26.4586 | 0.1 | air |  |
| 11 | 26.92007 | 3.91 | 1.648 / 33.79 |  |
| 12 | 175.6295 | 24.08 | air |  |
| 13 | infinity | 6.99 | air | stop |
| 14 | 80 | 2.33 | 1.515 / 63.86 | asphere |
| 15 | -27.3385 | 0.1 | air | asphere |
| 16 | -138.107 | 3.7 | 1.497 / 81.55 |  |
| 17 | -10.6385 | 0.6 | 1.785 / 25.68 |  |
| 18 | 73.32054 | 2.27 | air |  |
| 19 | -31.28 | 0.8 | 1.7 / 30.13 |  |
| 20 | 31.28 | 5.38 | 1.497 / 81.55 |  |
| 21 | -22.5295 | 0.1 | air |  |
| 22 | 300 | 5.42 | 1.847 / 23.78 |  |
| 23 | -21.9708 | 24.85 | air |  |
| 24 | infinity | 15 | 1.516 / 64.14 | plane plate |
| 25 | infinity | 0.65 | 1.488 / 70.24 | plane plate |
| 26 | infinity | 1.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.95E-06 | -1.88E-07 | -6.49E-09 | 2.97E-10 |
| 15 | 4.423444 | 4.9E-05 | 4.49E-08 | -1.42E-08 | 3.97E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.37 | mm | 0.0655 | printed | Tables 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the spaces of the table add up to 126, not to the printed total length of 127.
  The missing 1 mm belong behind the last lens, where only the display distance shows them: it is
  1.5 here instead of 0.5. With it the lens is sharp for a screen about 1.6 m away.
- The table was read by an AI from the text of the patent and traced before it was taken.
