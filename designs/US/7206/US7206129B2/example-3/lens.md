# Zoom viewfinder, 6 elements

- lens: US7206129B2/example-3
- source: US7206129B2
- example: Example 3, in text.md
- type: zoom viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 32.21 to 8.73
- magnification: 0.29 to 1.04
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Corporation from the patent "Real image type zoom finder, and imaging
system incorporating the same". It has 6 elements and eight aspheric surfaces. It makes a real image
inside, and two prisms turn it upright. The magnification is 0.29 to 1.04. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 16.
- Aperture: not given. No expected value depends on it. Use a pupil of 4 mm at the eye for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 32.21 | 4.91 | 0.69 | 5.28 |
| 2 | 8.73 | 0.8 | 9.21 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.563 | 1 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 7.681 | d2 | air |  |
| 3 | 5.128 | 2.24 | 1.49236 / 57.86 | element 2, asphere |
| 4 | -12.175 | d4 | air |  |
| 5 | -5.515 | 0.85 | 1.49236 / 57.86 | element 3, asphere |
| 6 | 5.407 | d6 | air | asphere |
| 7 | 5.504 | 2.82 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -8.566 | 0.5 | air | asphere |
| 9 | infinity | 12.55 | 1.56883 / 56.36 | prism, unfolded |
| 10 | infinity | 2.18 | air |  |
| 11 | infinity | 0 | air | field stop, image inside |
| 12 | 15.034 | 27.9 | 1.52542 / 55.78 | element 5, prism with a curved face, unfolded |
| 13 | infinity | 0.95 | air |  |
| 14 | 13.678 | 1.8 | 1.49236 / 57.86 | element 6, asphere |
| 15 | -33.937 | 15.5 | air | asphere |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.57 | 5.85E-04 | 2.02E-05 | -1.82E-06 | 4.29E-08 |
| 3 | -0.49 | -1.13E-03 | -1.08E-05 | 2.43E-07 | 2.81E-08 |
| 5 | -1.41 | -2.83E-03 | -6.75E-05 | -1.38E-04 | 3.92E-05 |
| 6 | 1.3 | -5.38E-03 | 8.55E-05 | -6.37E-05 | 1.18E-05 |
| 7 | -0.39 | 4.38E-04 | -4.43E-05 | 1.14E-05 | -1.38E-07 |
| 8 | -0.72 | 2.04E-03 | 5.24E-05 | -1.02E-06 | 9.94E-07 |
| 14 | 0.91 | 2.49E-04 | 5.7E-06 | -1.24E-06 | 6.66E-08 |
| 15 | -8.78 | 3.52E-04 | 2.38E-06 | -6.58E-07 | 5.18E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 10, the objective | position 1 | 5.704753 | mm | 0.0029 | printed | table of Example 3 in text.md |
| f_objective_2 | focal length of surfaces 1 to 10, the objective | position 2 | 20.55027 | mm | 0.0103 | printed | table of Example 3 in text.md |
| magnification_1 | angular magnification for small angles | position 1 | -0.29 |  | 0.008 | printed | table of Example 3 in text.md |
| magnification_2 | angular magnification for small angles | position 2 | -1.04 |  | 0.008 | printed | table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the magnification without a sign. The lens alone turns the picture around, so it
  is negative here.
- The formula in the patent has "1-P(y/r)^2" and the table prints "K". The printed K is taken as the
  usual conic constant: real rays leave nearly parallel with it, and up to twenty times worse if 1
  is subtracted.
- With the object at 3000 mm the image inside falls on surface 11 in both positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
