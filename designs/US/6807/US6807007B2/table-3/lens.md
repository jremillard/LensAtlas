# Telescope with steadied picture, 9.7 times

- lens: US6807007B2/table-3
- source: US6807007B2
- example: Table 3 in text.md
- type: telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope with a steadied picture by PENTAX Corporation, 9.7 times, from the patent on image-blur
correcting viewing optical systems. A part of the objective moves sideways against shake. The prisms
that turn the picture upright are drawn straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Half field: 2.5 degrees.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.762 | 2.9 | 1.51633 / 64.1 | element 1 |
| 2 | 112.83 | 38.26 | air |  |
| 3 | -57.793 | 2 | 1.62004 / 36.3 | element 2 |
| 4 | 47.305 | 1.8 | air |  |
| 5 | 131.446 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | -146.964 | 3 | air |  |
| 7 | 46.878 | 2.4 | 1.49176 / 57.4 | element 4 |
| 8 | -122.792 | 25.05 | air | asphere |
| 9 | infinity | 34 | 1.56883 / 56.3 | prism, drawn straight |
| 10 | infinity | 1.5 | air |  |
| 11 | infinity | 32 | 1.56883 / 56.3 | prism, drawn straight |
| 12 | infinity | 5.66 | air |  |
| 13 | -93.62 | 4 | 1.49176 / 57.4 | element 5 |
| 14 | 93.62 | 14.83 | air | asphere |
| 15 | 23.936 | 6.77 | 1.49176 / 57.4 | element 6 |
| 16 | -10.075 | 0.7 | air | asphere |
| 17 | -11.19 | 2 | 1.58547 / 29.9 | element 7 |
| 18 | 25.294 | 0.2 | air |  |
| 19 | 24.157 | 6.2 | 1.49176 / 57.4 | element 8 |
| 20 | -15.26 | 0.5 | air |  |
| 21 | 22.703 | 3.5 | 1.60311 / 60.7 | element 9 |
| 22 | -75.123 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | 0 | 1.68E-06 |
| 14 | 0 | -1.2E-05 |
| 16 | -1 | -4.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 9.7 |  | 0.06 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 9.701; the light reaches the eye with -0.97
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
