# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 3.05

- lens: US12656588B2/example-2
- source: US12656588B2
- example: Example 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 2.01 to 3.05
- half_field_deg: 37.19 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 4 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/2.01 to 3.05, with a
half field of 37.19 to 19.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 2.01 | 37.19 | 35.082 | 23.209 | 2.147 | 10.19 | 0.574 | 0.8 | 11.89048 |
| 2 | 46.74 | 3.05 | 19.8 | 4.731 | 1 | 27.008 | 7.027 | 11.375 | 20.651 | 12.24166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.134 | 2.713 | 1.535 / 55.71 | asphere |
| 2 | -99.168 | 1.2 | air | asphere |
| 3 | 99.54 | 2.5 | 1.4875 / 70.24 |  |
| 4 | 26.753 | 15.676 | air |  |
| 5 | -85.935 | 2.124 | 1.4875 / 70.24 |  |
| 6 | 68.773 | d6 | air |  |
| 7 | -424.689 | 5.174 | 1.7552 / 27.51 |  |
| 8 | -111.974 | 3.302 | air |  |
| 9 | 54.303 | 9.625 | 1.762 / 40.10 |  |
| 10 | -56.127 | 1.2 | 1.7283 / 28.46 |  |
| 11 | 2901.403 | d11 | air |  |
| 12 | 41.646 | 4.508 | 1.4388 / 94.66 |  |
| 13 | -296.89 | d13 | air |  |
| 14 | -182.757 | 1.2 | 1.62 / 36.26 |  |
| 15 | 34.852 | d15 | air |  |
| 16 | -26.342 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -80 | 0.967 | air | asphere |
| 18 | 107.415 | 1.2 | 1.7552 / 27.51 |  |
| 19 | 51.383 | 5.782 | 1.497 / 81.55 |  |
| 20 | -27.871 | d20 | air |  |
| 21 | -36.967 | 1.258 | 1.7174 / 29.52 |  |
| 22 | 51.707 | 7.033 | 1.497 / 81.55 |  |
| 23 | -51.47 | 0.5 | air |  |
| 24 | 161.815 | 7.601 | 1.7552 / 27.51 |  |
| 25 | -49.074 | d25 | air |  |
| 26 | 869.776 | 9.033 | 1.497 / 81.55 |  |
| 27 | -71.607 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.991 | 2.408311E-05 | -3.401476E-08 | 3.990211E-11 | -2.973326E-14 | 1.127176E-17 | -3.750312E-23 | -3.678011E-25 | -1.974549E-27 | 1.036649E-30 |
| 2 | -18.524 | 2.403003E-05 | -3.170813E-08 | 3.111077E-11 | -2.211033E-14 | 2.002062E-17 | -2.453815E-20 | 1.596455E-23 | -3.326071E-27 | -2.942257E-31 |
| 16 | -0.87 | -1.732947E-06 | -1.07048E-07 | 8.30142E-10 | -8.001208E-12 | 5.047189E-14 | -1.367595E-16 | -2.996037E-27 | 0 | 0 |
| 17 | -100 | -9.54091E-06 | 1.17986E-07 | -9.03715E-10 | 2.61689E-12 | 6.99559E-15 | -8.91007E-24 | -3.09055E-27 | -4.74894E-28 | -1.80867E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 13 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light does not focus at the printed last distance of 10.36 mm: at the wide end it focuses 1.5
  mm further back. Focal lengths and total length agree with the printed values and no single
  misprint could be proven, so one of the spaces behind the last lens is probably wrong. The last
  distance used here is calculated.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
