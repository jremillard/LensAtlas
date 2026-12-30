# Projection zoom lens, 14 elements, 5.76 mm, f/2.55

- lens: US9864175B2/example-4
- source: US9864175B2
- example: Example 4, in text.md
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
has 14 elements with 6 aspheric surfaces. The focal length is 5.76 mm at f/2.55, with a half field
of 62.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d14 | d20 | d31 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.55 | 62.9 | 18.53 | 3.08 | 3.08 | 0.05051615 | 690 |
| 2 | 5.76 | 2.55 | 62.9 | 18.62 | 3.57 | 2.63 | 0.06313382 | 506 |
| 3 | 5.76 | 2.55 | 62.9 | 18.46 | 2.57 | 3.52 | 0.03913243 | 1072 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.084 | 6.5 | 1.5247 / 56.2 | asphere |
| 2 | 57.051 | d2 | air | asphere |
| 3 | 47.458 | 1.7 | 2.0027 / 19.3 |  |
| 4 | 30.916 | 2.7 | air |  |
| 5 | 39.282 | 1.7 | 1.5247 / 56.2 | asphere |
| 6 | 19.17 | 17.3 | air | asphere |
| 7 | -58.173 | 5.3 | 1.7725 / 49.6 |  |
| 8 | -113.485 | 0.4 | air |  |
| 9 | 253.356 | 3 | 1.699 / 30.1 |  |
| 10 | -483.494 | 1.3 | air |  |
| 11 | -129.133 | 9.6 | 1.7445 / 51.0 |  |
| 12 | 33.823 | 2.5 | air |  |
| 13 | 31.447 | 15 | 1.705 / 33.0 |  |
| 14 | -127.815 | d14 | air |  |
| 15 | 25.905 | 1.8 | 1.7725 / 49.6 |  |
| 16 | 16.197 | 2.3 | air |  |
| 17 | 30.655 | 8.2 | 1.7635 / 24.7 |  |
| 18 | -300.662 | 1.4 | air |  |
| 19 | -33.969 | 9.4 | 1.497 / 81.6 |  |
| 20 | -24.851 | d20 | air |  |
| 21 | infinity | 4 | air |  |
| 22 | -22.063 | 1.5 | 1.834 / 37.3 |  |
| 23 | 1149.974 | 0.3 | air |  |
| 24 | 19.201 | 4.7 | 1.497 / 81.6 |  |
| 25 | -34.92 | 0.3 | air |  |
| 26 | 37.685 | 1.5 | 1.9229 / 20.9 |  |
| 27 | 18.424 | 0.3 | air |  |
| 28 | 17.061 | 6.4 | 1.4875 / 70.4 | asphere |
| 29 | -20.6 | 24 | air | asphere |
| 30 | infinity | 1.1 | 1.516798 / 64.1983 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.281E-05 | -5.1982E-09 | 5.9241E-14 | 1.2162E-15 | -4.8629E-19 | 6.1699E-23 | 2.3209E-28 | -1.1098E-32 | 4.3389E-37 |
| 2 | -3.12165 | -4.0251E-06 | 3.6968E-08 | -3.5711E-11 | 3.095E-14 | -6.0908E-17 | 6.9096E-20 | -1.3167E-23 | 5.5731E-28 | -6.3918E-31 |
| 5 | 0 | 5.8202E-06 | 8.4213E-10 | -1.1566E-11 | -5.8637E-15 | 4.5402E-19 | 3.8288E-20 | -6.4634E-24 | 1.8921E-26 | 6.4402E-29 |
| 6 | 0.00514 | 2.1932E-05 | -6.6623E-08 | -6.0674E-11 | -1.2043E-13 | 4.7866E-19 | 1.1046E-18 | -3.1087E-22 | 5.0634E-24 | -2.8765E-26 |
| 28 | -0.77486 | -2.1346E-05 | 1.3529E-07 | 5.1247E-10 | -7.8957E-12 | 0 | 0 | 0 | 0 | 0 |
| 29 | -1.26874 | 2.736E-05 | 3.5248E-07 | -1.2711E-09 | 1.6851E-11 | -8.4319E-16 | 4.015E-21 | -1.172E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.127 | printed | Table 13 |
| f_2 | focal length | position 2 | 5.76 | mm | 0.127 | printed | Table 13 |
| f_3 | focal length | position 3 | 5.76 | mm | 0.127 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is sharp over the whole
  field at every position.
- Table 14 prints C4 of surface 28 as +2.1346E-05. The sign is a misprint: example 2 has the same
  lens with -2.1349E-05, and only with the minus sign is the lens sharp.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies about 80 mm in front of the display (found by ray tracing). The
  printed focal length is the nominal one; it changes by about 1 % with focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
