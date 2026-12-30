# Zoom viewfinder, 4 elements

- lens: US8712232B1/example-3
- source: US8712232B1
- example: Example 3, in text.md
- type: zoom viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 34.8 to 8.6
- magnification: 0.3 to 1.21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Fujifilm Corporation from the patent "Real-image zoom viewfinder and imaging
apparatus". It has 4 elements and four aspheric surfaces. It makes a real image inside, and two
prisms turn it upright. The magnification is 0.3 to 1.21. The table gives 2 positions.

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
| 1 | 34.8 | 19.687 | 0.5 | 9.72 |
| 2 | 8.6 | 1.454 | 0.667 | 27.786 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.792 | 1.8 | 1.58364 / 30.27 | element 1, asphere |
| 2 | 4.1567 | 1.4 | air | asphere |
| 3 | infinity | 7.628 | 1.84666 / 23.78 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 19.4374 | 2.5 | 1.49023 / 57.45 | element 2 |
| 6 | -12.4582 | d6 | air | asphere |
| 7 | 14.2734 | 1.75 | 1.48749 / 70.23 | element 3 |
| 8 | 33.1381 | d8 | air |  |
| 9 | infinity | 9 | 1.49023 / 57.45 | prism, unfolded |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 19.125 | 1.49023 / 57.45 | prism, unfolded |
| 12 | infinity | 2 | air |  |
| 13 | 23.0091 | 3 | 1.49023 / 57.45 | element 4 |
| 14 | -12.9246 | 15 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.8595296 | -4.0491039E-03 | 2.0081894E-04 | -5.2882852E-06 | 5.5570715E-08 |
| 2 | -5.517732 | 1.0864119E-03 | -1.7691967E-04 | 1.5223003E-05 | -3.9533365E-07 |
| 6 | -14.797472 | -7.4072091E-04 | 3.0253532E-05 | -9.0404691E-07 | 1.2266977E-08 |
| 14 | 4.7981733 | 2.4495478E-04 | 2.7098864E-05 | -1.2564037E-06 | 3.9652919E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, with the eye at the last surface | position 1 | -0.3 |  | 0.006 | printed | Table 3A in text.md |
| magnification_2 | angular magnification for small angles, with the eye at the last surface | position 2 | -1.21 |  | 0.018 | printed | Table 3A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the space d4 as "19.68 7 1.454". It is read as 19.687 and 1.454:
  only then the whole length is the same in both positions, and both magnifications fit.
- The distance of the eye is not printed. 15 mm is taken: with it the printed magnifications of all
  six examples follow from the tables within 1.5 % or 0.006.
- The light leaves for an eye set to -2.9 dioptres. The table prints the magnification without a
  sign; the lens alone turns the picture around, so it is negative here.
- The patent uses the surface formula with K multiplied by the square of the curvature and without
  the 1 of the usual conic constant. Here 1 is subtracted from each printed K. Real rays leave far
  more nearly parallel with this than with the printed numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
