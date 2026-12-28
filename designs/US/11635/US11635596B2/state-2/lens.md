# Telephoto lens with Forbes surfaces, 5 elements, 15 mm, f/3.35

- lens: US11635596B2/state-2
- source: US11635596B2
- example: state-2, tables 1, 2
- type: telephoto lens
- elements: 5
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 3.35
- half_field_deg: 7.136
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Corephotonics Ltd., from the patent "Two-state zoom folded camera". It has 5
elements with 10 surfaces with Forbes Qcon polynomials up to order 14. The focal length is 15 mm at
f/3.35, with a half field of 7.136 degrees. This is the short state of a two-state zoom: the first
lens alone. With the second group in front it is the file state-1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 4.5.
- Half field: 7.1365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.84 | air | S14 in the patent, stop |
| 2 | 3.349 | 1.523 | 1.484 / 84.146 | S13 in the patent, element 1, Forbes Qcon |
| 3 | 24.95 | 2.152 | air | S12 in the patent, Forbes Qcon |
| 4 | -9.451 | 0.518 | 1.65 / 21.513 | S11 in the patent, element 2, Forbes Qcon |
| 5 | 5.197 | 0.081 | air | S10 in the patent, Forbes Qcon |
| 6 | 4.471 | 0.883 | 1.534 / 55.663 | S9 in the patent, element 3, Forbes Qcon |
| 7 | 248.667 | 0.368 | air | S8 in the patent, Forbes Qcon |
| 8 | -6.712 | 0.436 | 1.534 / 55.663 | S7 in the patent, element 4, Forbes Qcon |
| 9 | 3.728 | 0.079 | air | S6 in the patent, Forbes Qcon |
| 10 | 2.84 | 0.853 | 1.65 / 21.513 | S5 in the patent, element 5, Forbes Qcon |
| 11 | 13.571 | 5.46 | air | S4 in the patent, Forbes Qcon |
| 12 | infinity | 0.21 | 1.516 / 64.167 | S3 in the patent |
| 13 | infinity | 0.5 | air | S2 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.263 | 2.754 | 0.0688 | 0.00871 | 0.00115 | 1.54E-05 | 6.84E-07 | -9.92E-08 |
| 3 | -81.481 | 2.754 | 0.0812 | -0.00615 | -4.95E-05 | -0.000113 | 6.61E-05 | 1.87E-06 |
| 4 | -3.312 | 1.953 | 0.0774 | -0.00373 | 0.00348 | -0.000587 | 0.000368 | -5.19E-05 |
| 5 | -1.581 | 1.953 | 0.11 | 0.0834 | 0.0432 | 0.0231 | 0.00994 | 0.00284 |
| 6 | -1.064 | 1.903 | -0.077 | 0.00348 | -0.00994 | 0.00366 | 0.00175 | 0.00137 |
| 7 | 116.131 | 1.903 | -0.00211 | -0.0266 | -0.035 | -0.0136 | -0.0103 | -0.00209 |
| 8 | -8.169 | 1.833 | -0.156 | 0.019 | -0.00415 | 0.000886 | -0.00573 | -0.000455 |
| 9 | -17.754 | 1.833 | -0.0332 | 0.0156 | -0.00687 | 0.00424 | -0.00127 | 0.000459 |
| 10 | -6.008 | 1.858 | -0.015 | 0.0173 | -0.00619 | 0.0015 | -7.16E-05 | 1.84E-05 |
| 11 | -0.834 | 1.858 | -0.0355 | 0.00606 | -0.000226 | -0.000515 | 0.000226 | 2.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.51 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent lists the surfaces from the image to the object. They are turned round here, so the
  radii and the coefficients have the opposite sign.
- The prism in front is left out. Its faces are flat and stand in parallel light, so it changes
  nothing in the image.
- The entrance pupil diameter is taken from the clear radius (D/2) of the first surface that limits
  the beam. The patent prints no field angle. The half field here belongs to the printed clear
  radius of the image, 1.878 mm.
- A second AI compared the numbers with the source and found no mistake.
