# Projection zoom lens, 12 elements, 5.75 mm, f/2.55

- lens: US9864175B2/example-5
- source: US9864175B2
- example: Example 5, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.75
- f_number: 2.55
- half_field_deg: 62.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Lens for projection, and image display device". It
has 12 elements with 6 aspheric surfaces. The focal length is 5.75 mm at f/2.55, with a half field
of 62.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d17 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.75 | 2.55 | 62.8 | 19.09 | 13.36 | 4.33 | 0.0229964 | 690 |
| 2 | 5.75 | 2.55 | 62.8 | 19.14 | 14.1 | 3.54 | 0.04327935 | 415 |
| 3 | 5.75 | 2.55 | 62.8 | 18.83 | 12.95 | 5.01 | -0.007535135 | 1380 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.27 | 6.4 | 1.5247 / 56.2 | asphere |
| 2 | 58.787 | d2 | air | asphere |
| 3 | 47.489 | 1.7 | 2.0027 / 19.3 |  |
| 4 | 31.173 | 2.7 | air |  |
| 5 | 39.447 | 1.5 | 1.5247 / 56.2 | asphere |
| 6 | 19.243 | 17.7 | air | asphere |
| 7 | -59.857 | 10.3 | 1.7725 / 49.6 |  |
| 8 | 46.585 | 2.9 | air |  |
| 9 | 41.187 | 9.7 | 1.7174 / 29.5 |  |
| 10 | -96.095 | d10 | air |  |
| 11 | 23.605 | 1.5 | 1.7725 / 49.6 |  |
| 12 | 15.609 | 2.4 | air |  |
| 13 | 27.326 | 8.6 | 1.7847 / 25.7 |  |
| 14 | 476.034 | 1.7 | air |  |
| 15 | -32.608 | 9.3 | 1.497 / 81.6 |  |
| 16 | -22.997 | 2.1 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -22.554 | 1.5 | 1.834 / 37.3 |  |
| 19 | 663.506 | 0.3 | air |  |
| 20 | 19.531 | 4.8 | 1.497 / 81.6 |  |
| 21 | -34.402 | 0.3 | air |  |
| 22 | 37.77 | 1.5 | 1.9229 / 20.9 |  |
| 23 | 19.242 | 0.3 | air |  |
| 24 | 17.701 | 6.4 | 1.4875 / 70.4 | asphere |
| 25 | -22.199 | 24 | air | asphere |
| 26 | infinity | 1.1 | 1.5168 / 64.2 | plane plate |
| 27 | infinity | d27 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2958E-05 | -5.2126E-09 | 5.8389E-14 | 1.2167E-15 | -4.8653E-19 | 6.1557E-23 | 2.6708E-28 | 0 | 0 |
| 2 | -3.69518 | -3.8295E-06 | 3.6772E-08 | -3.566E-11 | 3.1445E-14 | -6.0168E-17 | 6.8482E-20 | -1.5695E-23 | 0 | 0 |
| 5 | 0 | 6.5689E-06 | -1.0371E-09 | -1.1112E-11 | -3.8339E-15 | 2.1275E-18 | 3.9928E-20 | -5.7601E-24 | 1.7235E-26 | 5.7579E-29 |
| 6 | 0.01229 | 2.1644E-05 | -6.5179E-08 | -5.6256E-11 | -1.1387E-13 | -8.4791E-18 | 8.874E-19 | -8.9537E-22 | 4.7937E-24 | -1.9438E-26 |
| 24 | -0.68717 | -1.8729E-05 | 8.5057E-08 | 4.7705E-10 | -4.6594E-12 | 0 | 0 | 0 | 0 | 0 |
| 25 | -1.53165 | 3.0179E-05 | 3.4374E-07 | -1.6739E-09 | 2.0084E-11 | -8.4331E-16 | -2.5548E-22 | -1.1704E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.75 | mm | 0.127 | printed | Table 17 |
| f_2 | focal length | position 2 | 5.75 | mm | 0.127 | printed | Table 17 |
| f_3 | focal length | position 3 | 5.75 | mm | 0.127 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is sharp over the whole
  field at every position.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies about 80 mm in front of the display (found by ray tracing). The
  printed focal length is the nominal one; it changes by about 1 % with focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
