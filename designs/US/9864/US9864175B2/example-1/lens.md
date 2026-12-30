# Projection zoom lens, 14 elements, 5.76 mm, f/2.55

- lens: US9864175B2/example-1
- source: US9864175B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.76
- f_number: 2.55
- half_field_deg: 62.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Lens for projection, and image display device". It
has 14 elements with 5 aspheric surfaces. The focal length is 5.76 mm at f/2.55, with a half field
of 62.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 | d30 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.55 | 62.9 | 3.76 | 3.31 | 0.1371222 | 705 |
| 2 | 5.76 | 2.55 | 62.9 | 3.61 | 3.47 | 0.1486211 | 523 |
| 3 | 5.76 | 2.55 | 62.9 | 4.29 | 2.79 | 0.1337185 | 1062 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.873 | 6.5 | 1.5247 / 56.2 | asphere |
| 2 | 59.543 | 17.6 | air | asphere |
| 3 | 50.005 | 1.5 | 1.9229 / 20.9 |  |
| 4 | 31.127 | 3.5 | air |  |
| 5 | 39.567 | 1.6 | 1.5247 / 56.2 | asphere |
| 6 | 19.552 | 17.7 | air | asphere |
| 7 | -57.001 | 7.3 | 1.7725 / 49.6 |  |
| 8 | -98.785 | 1.4 | air |  |
| 9 | 846.309 | 5.5 | 1.7174 / 29.5 |  |
| 10 | -93.668 | 1.3 | air |  |
| 11 | -66.399 | 7.6 | 1.713 / 53.9 |  |
| 12 | 37.689 | 2 | air |  |
| 13 | 36.302 | 9.5 | 1.7135 / 28.1 |  |
| 14 | -102.499 | d14 | air |  |
| 15 | 25.387 | 1.9 | 1.7725 / 49.6 |  |
| 16 | 14.95 | 2.5 | air |  |
| 17 | 27.799 | 5.9 | 1.699 / 30.1 |  |
| 18 | infinity | 1.5 | air |  |
| 19 | -35.325 | 10.1 | 1.497 / 81.6 |  |
| 20 | -21.04 | d20 | air |  |
| 21 | infinity | 3.6 | air |  |
| 22 | -19.126 | 1.5 | 1.834 / 37.3 |  |
| 23 | -176.595 | 0.3 | air |  |
| 24 | 23.02 | 5 | 1.497 / 81.6 |  |
| 25 | -29.553 | 0.5 | air |  |
| 26 | 32.583 | 1.5 | 1.9229 / 20.9 |  |
| 27 | 18.038 | 8.4 | 1.5168 / 64.2 |  |
| 28 | -24.818 | 24 | air | asphere |
| 29 | infinity | 1.1 | 1.5168 / 64.2 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2782E-05 | -5.188E-09 | 6.111E-14 | 1.2163E-15 | -4.8641E-19 | 6.1636E-23 | 2.0803E-28 | -1.5008E-32 | 1.0972E-35 |
| 2 | -3.13791 | -4.4052E-06 | 3.6435E-08 | -3.4915E-11 | 3.1234E-14 | -6.1797E-17 | 6.7928E-20 | -1.3538E-23 | 1.1499E-27 | -6.9572E-31 |
| 5 | 0 | 5.7935E-06 | 6.6393E-10 | -1.2218E-11 | -7.7292E-15 | 7.7207E-19 | 3.9049E-20 | -6.9047E-24 | 1.8264E-26 | 6.4072E-29 |
| 6 | 0.00176 | 2.1791E-05 | -6.6557E-08 | -6.0931E-11 | -1.2366E-13 | -1.5351E-17 | 1.0605E-18 | -4.1268E-22 | 5.0031E-24 | -2.3351E-26 |
| 28 | -2.0599 | 3.6035E-05 | 3.6414E-07 | -2.4268E-09 | 1.6945E-11 | -8.4467E-16 | 3.9036E-21 | -1.1916E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.127 | printed | Table 1 |
| f_2 | focal length | position 2 | 5.76 | mm | 0.127 | printed | Table 1 |
| f_3 | focal length | position 3 | 5.76 | mm | 0.127 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is sharp over the whole
  field at every position.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies about 80 mm in front of the display (found by ray tracing). The
  printed focal length is the nominal one; it changes by about 1 % with focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
