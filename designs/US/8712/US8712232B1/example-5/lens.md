# Zoom viewfinder, 4 elements

- lens: US8712232B1/example-5
- source: US8712232B1
- example: Example 5, in text.md
- type: zoom viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 37.6 to 11.1
- magnification: 0.23 to 0.93
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Fujifilm Corporation from the patent "Real-image zoom viewfinder and imaging
apparatus". It has 4 elements and four aspheric surfaces. It makes a real image inside, and two
prisms turn it upright. The magnification is 0.23 to 0.93. The table gives 2 positions.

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
| 1 | 37.6 | 19.318 | 0.608 | 9.328 |
| 2 | 11.1 | 1.975 | 0.678 | 26.601 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.6614 | 1.8 | 1.58364 / 30.2 | element 1, asphere |
| 2 | 4.0149 | 1.4 | air | asphere |
| 3 | infinity | 7.628 | 1.84666 / 23.7 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | -124.8886 | 2.5 | 1.49023 / 57.4 | element 2 |
| 6 | -9.1817 | d6 | air | asphere |
| 7 | 10.9708 | 1.75 | 1.48749 / 70.2 | element 3 |
| 8 | 65.031 | d8 | air |  |
| 9 | infinity | 9 | 1.49023 / 57.4 | prism, unfolded |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 19.125 | 1.49023 / 57.4 | prism, unfolded |
| 12 | infinity | 2 | air |  |
| 13 | 16.6454 | 3 | 1.49023 / 57.4 | element 4 |
| 14 | -16.1093 | 15 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.4666645 | -2.8985384E-03 | 1.9102447E-04 | -4.9108365E-06 | 4.5133632E-08 |
| 2 | -5.5509086 | 2.0014462E-03 | -1.0833198E-04 | 1.452283E-05 | -4.5660944E-07 |
| 6 | -8.8401972 | -1.1610273E-03 | 3.3380382E-05 | -6.9606978E-07 | 4.5559952E-09 |
| 14 | 8.8041449 | 2.1676614E-04 | 3.1637813E-05 | -1.5495305E-06 | 4.8738209E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, with the eye at the last surface | position 1 | -0.23 |  | 0.006 | printed | Table 5A in text.md |
| magnification_2 | angular magnification for small angles, with the eye at the last surface | position 2 | -0.93 |  | 0.014 | printed | Table 5A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the eye is not printed. 15 mm is taken: with it the printed magnifications of all
  six examples follow from the tables within 1.5 % or 0.006.
- The light leaves for an eye set to -4.4 dioptres. The table prints the magnification without a
  sign; the lens alone turns the picture around, so it is negative here.
- The patent uses the surface formula with K multiplied by the square of the curvature and without
  the 1 of the usual conic constant. Here 1 is subtracted from each printed K. Real rays leave far
  more nearly parallel with this than with the printed numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
