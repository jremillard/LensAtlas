# Projection lens, 15 elements, focal length 1

- lens: US7663806B2/example-1
- source: US7663806B2
- example: Table 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 15 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 60.2 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 154.49 from surface 1.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.377 | 1.115 | 1.491 / 57.6 | element 1, asphere |
| 2 | 51.081 | 1.524 | air | asphere |
| 3 | 9.705 | 0.478 | 1.713 / 53.9 | element 2 |
| 4 | 5.238 | 1.152 | air |  |
| 5 | 9.025 | 0.478 | 1.773 / 49.6 | element 3 |
| 6 | 3.925 | 2.068 | air |  |
| 7 | -232.72 | 0.39 | 1.806 / 33.3 | element 4 |
| 8 | 3.84 | 2.724 | air |  |
| 9 | 7.856 | 1.115 | 1.773 / 49.6 | element 5 |
| 10 | 2.782 | 1.834 | 1.689 / 31.1 | element 6 |
| 11 | -46.823 | 1.593 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 10.601 | 1.318 | 1.847 / 23.8 | element 7 |
| 14 | -13.723 | 0.211 | air |  |
| 15 | -7.464 | 0.655 | 1.773 / 49.6 | element 8 |
| 16 | 6.765 | 0.048 | air |  |
| 17 | 3.778 | 1.013 | 1.487 / 70.2 | element 9 |
| 18 | -4.802 | 0.048 | air |  |
| 19 | -10.986 | 0.478 | 1.51 / 56.2 | element 10, asphere |
| 20 | -20.68 | 0.092 | air | asphere |
| 21 | 57.342 | 0.191 | 1.773 / 49.6 | element 11 |
| 22 | 3.146 | 1.374 | 1.497 / 81.6 | element 12 |
| 23 | -4.625 | 0.048 | air |  |
| 24 | -17.109 | 0.207 | 1.805 / 25.4 | element 13 |
| 25 | 4.653 | 1.239 | 1.497 / 81.6 | element 14 |
| 26 | -6.82 | 0.186 | air |  |
| 27 | 8.395 | 1.45 | 1.497 / 81.6 | element 15 |
| 28 | -4.721 | 1.481 | air |  |
| 29 | infinity | 4.101 | 1.517 / 64.2 | glass block or cover glass |
| 30 | infinity | 0.01464303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.404E-02 | 1.596E-03 | -7.808E-04 | 9.079E-05 | 7.207E-07 | -6.669E-07 | -1.103E-08 | 3.218E-09 | 5.596E-10 | -5.199E-11 |
| 2 | -1 | 1.843E-02 | -2.058E-03 | 2.051E-04 | -2.416E-05 | -2.521E-06 | 1.784E-07 | 6.377E-08 | -4.543E-09 | -9.131E-12 | -3.341E-12 |
| 19 | 0 | 0 | -4.477E-03 | 2.586E-04 | -2.264E-05 | -8.441E-05 | -6.405E-07 | -8.751E-08 | -2.49E-09 | 0 | 0 |
| 20 | 0 | 0 | 5.317E-03 | -2.494E-04 | 1.353E-05 | 4.643E-05 | 4.689E-07 | 6.702E-08 | 1.92E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The table was read by an AI from the text of the patent and traced before it was taken.
