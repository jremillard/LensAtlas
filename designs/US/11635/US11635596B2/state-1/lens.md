# Telephoto lens with Forbes surfaces, 9 elements, 30 mm, f/6.49

- lens: US11635596B2/state-1
- source: US11635596B2
- example: state-1, tables 1, 2
- type: telephoto lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 6.49
- half_field_deg: 3.582
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Corephotonics Ltd., from the patent "Two-state zoom folded camera". It has 9
elements with 18 surfaces with Forbes Qcon polynomials up to order 14. The focal length is 30 mm at
f/6.49, with a half field of 3.582 degrees. This is the tele state of a two-state zoom: a second
lens group of four elements (Z1 to Z4) stands in front of the first lens, which is the file state-2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: 4.6.
- Half field: 3.582 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.644 | 0.5 | 2.005 / 21 | S22 in the patent, element 1, Forbes Qcon |
| 2 | 5.556 | 0.06 | air | S21 in the patent, Forbes Qcon |
| 3 | 5.53 | 2 | 1.665 / 55.117 | S20 in the patent, element 2, Forbes Qcon |
| 4 | -88.558 | 3.27 | air | S19 in the patent, Forbes Qcon |
| 5 | 11.693 | 1.111 | 1.65 / 21.513 | S18 in the patent, element 3, Forbes Qcon |
| 6 | -12.476 | 0.06 | air | S17 in the patent, Forbes Qcon |
| 7 | -38.48 | 0.5 | 1.829 / 42.726 | S16 in the patent, element 4, Forbes Qcon |
| 8 | 3.166 | 2.435 | air | S15 in the patent, Forbes Qcon |
| 9 | infinity | -0.84 | air | S14 in the patent, stop |
| 10 | 3.349 | 1.523 | 1.484 / 84.146 | S13 in the patent, element 5, Forbes Qcon |
| 11 | 24.95 | 2.152 | air | S12 in the patent, Forbes Qcon |
| 12 | -9.451 | 0.518 | 1.65 / 21.513 | S11 in the patent, element 6, Forbes Qcon |
| 13 | 5.197 | 0.081 | air | S10 in the patent, Forbes Qcon |
| 14 | 4.471 | 0.883 | 1.534 / 55.663 | S9 in the patent, element 7, Forbes Qcon |
| 15 | 248.667 | 0.368 | air | S8 in the patent, Forbes Qcon |
| 16 | -6.712 | 0.436 | 1.534 / 55.663 | S7 in the patent, element 8, Forbes Qcon |
| 17 | 3.728 | 0.079 | air | S6 in the patent, Forbes Qcon |
| 18 | 2.84 | 0.853 | 1.65 / 21.513 | S5 in the patent, element 9, Forbes Qcon |
| 19 | 13.571 | 5.46 | air | S4 in the patent, Forbes Qcon |
| 20 | infinity | 0.21 | 1.516 / 64.167 | S3 in the patent |
| 21 | infinity | 0.5 | air | S2 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.548 | 3.75 | 0.0141 | 0.017 | 0.00403 | 0.000761 | 0 | 0 |
| 2 | 0.022 | 3.75 | 0.0504 | -0.0329 | -0.0098 | -0.00221 | 0 | 0 |
| 3 | -0.096 | 3.75 | 0.0451 | -0.0286 | -0.00354 | -0.000266 | 0 | 0 |
| 4 | -29.541 | 3.75 | -0.0518 | -0.0226 | 0.00267 | 0.000768 | 0 | 0 |
| 5 | -3.735 | 3.6 | -2.85 | -0.602 | -0.0816 | -0.000281 | 0 | 0 |
| 6 | 5.259 | 3.6 | -1.69 | -0.157 | -0.0669 | 0.00586 | 0 | 0 |
| 7 | -99.998 | 3.6 | -0.0534 | 0.381 | -0.0198 | 0.0108 | 0 | 0 |
| 8 | -0.624 | 3.6 | -0.851 | 0.2 | -0.0269 | 0.00474 | 0 | 0 |
| 10 | -0.263 | 2.754 | 0.0688 | 0.00871 | 0.00115 | 1.54E-05 | 6.84E-07 | -9.92E-08 |
| 11 | -81.481 | 2.754 | 0.0812 | -0.00615 | -4.95E-05 | -0.000113 | 6.61E-05 | 1.87E-06 |
| 12 | -3.312 | 1.953 | 0.0774 | -0.00373 | 0.00348 | -0.000587 | 0.000368 | -5.19E-05 |
| 13 | -1.581 | 1.953 | 0.11 | 0.0834 | 0.0432 | 0.0231 | 0.00994 | 0.00284 |
| 14 | -1.064 | 1.903 | -0.077 | 0.00348 | -0.00994 | 0.00366 | 0.00175 | 0.00137 |
| 15 | 116.131 | 1.903 | -0.00211 | -0.0266 | -0.035 | -0.0136 | -0.0103 | -0.00209 |
| 16 | -8.169 | 1.833 | -0.156 | 0.019 | -0.00415 | 0.000886 | -0.00573 | -0.000455 |
| 17 | -17.754 | 1.833 | -0.0332 | 0.0156 | -0.00687 | 0.00424 | -0.00127 | 0.000459 |
| 18 | -6.008 | 1.858 | -0.015 | 0.0173 | -0.00619 | 0.0015 | -7.16E-05 | 1.84E-05 |
| 19 | -0.834 | 1.858 | -0.0355 | 0.00606 | -0.000226 | -0.000515 | 0.000226 | 2.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.51 | printed | tables and text next to them |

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
- With the printed coefficients the axis is blurred by about 130 µm at full aperture in the given
  image plane, and by 27 µm at the best focus, which is 2.8 mm behind it. A changed sign or exponent
  of one coefficient in the front group would cure it, but more than one candidate does, so nothing
  was changed.
- A second AI compared the numbers with the source and found no mistake.
