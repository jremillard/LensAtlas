# Zoom viewfinder, 4 elements

- lens: US8712232B1/example-2
- source: US8712232B1
- example: Example 2, in text.md
- type: zoom viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 29.15 to 6.65
- magnification: 0.43 to 1.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Fujifilm Corporation from the patent "Real-image zoom viewfinder and imaging
apparatus". It has 4 elements and four aspheric surfaces. It makes a real image inside, and two
prisms turn it upright. The magnification is 0.43 to 1.72. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use a pupil of 3 mm at the eye for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 29.15 | 25.648 | 11.052 | 9.954 |
| 2 | 6.65 | 2.458 | 2.14 | 42.056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7422 | 1.8 | 1.58364 / 30.27 | element 1, asphere |
| 2 | 5.2965 | 1.4 | air | asphere |
| 3 | infinity | 7.628 | 1.84666 / 23.78 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 32.136 | 2.5 | 1.49023 / 57.45 | element 2 |
| 6 | -13.8448 | d6 | air | asphere |
| 7 | 21.3476 | 1.75 | 1.48749 / 70.23 | element 3 |
| 8 | 65.0217 | d8 | air |  |
| 9 | infinity | 9 | 1.49023 / 57.45 | prism, unfolded |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 19.125 | 1.49023 / 57.45 | prism, unfolded |
| 12 | infinity | 3.379 | air |  |
| 13 | 45.673 | 4.5 | 1.49023 / 57.45 | element 4 |
| 14 | -10.3661 | 15 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.4525891 | -4.0371102E-03 | 1.9977745E-04 | -5.3873564E-06 | 5.4786826E-08 |
| 2 | -8.523749 | 6.4923052E-04 | -1.789703E-04 | 1.5309439E-05 | -4.1997345E-07 |
| 6 | -18.304204 | -7.6213802E-04 | 3.0062815E-05 | -9.0948595E-07 | 1.2929386E-08 |
| 14 | 2.5483553 | 2.9693654E-04 | 2.6241764E-05 | -1.2547657E-06 | 4.0040595E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, with the eye at the last surface | position 1 | -0.43 |  | 0.006 | printed | Table 2A in text.md |
| magnification_2 | angular magnification for small angles, with the eye at the last surface | position 2 | -1.72 |  | 0.026 | printed | Table 2A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the eye is not printed. 15 mm is taken: with it the printed magnifications of all
  six examples follow from the tables within 1.5 % or 0.006.
- The light leaves for an eye set to 3.5 dioptres. The table prints the magnification without a
  sign; the lens alone turns the picture around, so it is negative here.
- The patent uses the surface formula with K multiplied by the square of the curvature and without
  the 1 of the usual conic constant. Here 1 is subtracted from each printed K. Real rays leave far
  more nearly parallel with this than with the printed numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
