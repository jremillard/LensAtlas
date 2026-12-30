# Zoom viewfinder, 6 elements

- lens: US7206129B2/example-2
- source: US7206129B2
- example: Example 2, in text.md
- type: zoom viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: afocal
- f_number: not given
- half_field_deg: 32.15 to 8.71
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
| 1 | 32.15 | 4.83 | 0.63 | 5.43 |
| 2 | 8.71 | 0.8 | 9.21 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.225 | 1.01 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 7.459 | d2 | air |  |
| 3 | 5.114 | 2.4 | 1.49236 / 57.86 | element 2, asphere |
| 4 | -11.782 | d4 | air |  |
| 5 | -6.753 | 0.85 | 1.49236 / 57.86 | element 3, asphere |
| 6 | 4.693 | d6 | air | asphere |
| 7 | 5.383 | 2.65 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -9.102 | 0.5 | air | asphere |
| 9 | infinity | 12.1 | 1.52542 / 55.78 | prism, unfolded |
| 10 | infinity | 2.18 | air |  |
| 11 | infinity | 0 | air | field stop, image inside |
| 12 | 14.533 | 27.9 | 1.52542 / 55.78 | element 5, prism with a curved face, unfolded |
| 13 | infinity | 0.95 | air |  |
| 14 | 14.717 | 1.8 | 1.49236 / 57.86 | element 6, asphere |
| 15 | -28.483 | 15.5 | air | asphere |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.12 | 6.85E-04 | 1.17E-05 | -1.46E-06 | 3.71E-08 |
| 3 | -0.51 | -1.15E-03 | -1.05E-05 | 7.53E-07 | 6.54E-10 |
| 5 | -1.37 | -4.53E-03 | -9.9E-05 | -9.25E-05 | 3.58E-05 |
| 6 | 1.19 | -8.35E-03 | 1.59E-04 | -6.44E-05 | 1.13E-05 |
| 7 | -0.36 | 5.42E-04 | -4.32E-05 | 1.43E-05 | -1.34E-07 |
| 8 | -1.5 | 2.05E-03 | 6.69E-05 | -1.29E-06 | 1.58E-06 |
| 14 | 1 | 2.94E-04 | 7.14E-06 | -8.48E-07 | 5.56E-08 |
| 15 | -9.1 | 4E-04 | 1.28E-06 | -1.45E-07 | 3.93E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 10, the objective | position 1 | 5.704724 | mm | 0.0029 | printed | table of Example 2 in text.md |
| f_objective_2 | focal length of surfaces 1 to 10, the objective | position 2 | 20.56929 | mm | 0.0103 | printed | table of Example 2 in text.md |
| magnification_1 | angular magnification for small angles | position 1 | -0.29 |  | 0.008 | printed | table of Example 2 in text.md |
| magnification_2 | angular magnification for small angles | position 2 | -1.04 |  | 0.008 | printed | table of Example 2 in text.md |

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
