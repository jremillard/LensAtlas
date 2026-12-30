# Zoom viewfinder, 4 elements

- lens: US8712232B1/example-6
- source: US8712232B1
- example: Example 6, in text.md
- type: zoom viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 32.8 to 8
- magnification: 0.34 to 1.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Fujifilm Corporation from the patent "Real-image zoom viewfinder and imaging
apparatus". It has 4 elements and four aspheric surfaces. It makes a real image inside, and two
prisms turn it upright. The magnification is 0.34 to 1.36. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use a pupil of 3 mm at the eye for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 32.8 | 31.759 | 8.232 | 10.005 |
| 2 | 8 | 10.373 | 0.566 | 39.057 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9432 | 1.8 | 1.68893 / 31.1 | element 1, asphere |
| 2 | 4.4135 | d2 | air | asphere |
| 3 | 26.9089 | 2.5 | 1.49023 / 57.45 | element 2 |
| 4 | -13.8516 | d4 | air | asphere |
| 5 | 20.3699 | 1.75 | 1.48749 / 70.23 | element 3 |
| 6 | 65.0003 | d6 | air |  |
| 7 | infinity | 9 | 1.49023 / 57.45 | prism, unfolded |
| 8 | infinity | 0.5 | air |  |
| 9 | infinity | 19.125 | 1.49023 / 57.45 | prism, unfolded |
| 10 | infinity | 2 | air |  |
| 11 | 25.0962 | 3 | 1.49023 / 57.45 | element 4 |
| 12 | -11.3311 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.2357762 | -3.9495989E-03 | 2.0335499E-04 | -5.383172E-06 | 5.7096493E-08 |
| 2 | -6.4983661 | 1.2207869E-03 | -1.8676617E-04 | 1.5336091E-05 | -3.946655E-07 |
| 4 | -18.899635 | -7.5278776E-04 | 2.9924229E-05 | -9.3524906E-07 | 1.3656249E-08 |
| 12 | 3.3338153 | 3.3125529E-04 | 2.5136223E-05 | -1.2702439E-06 | 4.1199501E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, with the eye at the last surface | position 1 | -0.34 |  | 0.006 | printed | Table 6A in text.md |
| magnification_2 | angular magnification for small angles, with the eye at the last surface | position 2 | -1.36 |  | 0.02 | printed | Table 6A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the eye is not printed. 15 mm is taken: with it the printed magnifications of all
  six examples follow from the tables within 1.5 % or 0.006.
- The light leaves for an eye set to -0.8 dioptres. The table prints the magnification without a
  sign; the lens alone turns the picture around, so it is negative here.
- The patent uses the surface formula with K multiplied by the square of the curvature and without
  the 1 of the usual conic constant. Here 1 is subtracted from each printed K. Real rays leave far
  more nearly parallel with this than with the printed numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
