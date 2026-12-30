# Projection zoom lens, 14 elements, 5.76 mm, f/2.55

- lens: US9864175B2/example-2
- source: US9864175B2
- example: Example 2, in text.md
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

| position | focal length | F-number | half field (deg) | d14 | d20 | d31 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.55 | 62.9 | 3.08 | 3.07 | 0.03161192 | 690 |
| 2 | 5.76 | 2.55 | 62.9 | 3.73 | 2.45 | 0.04636397 | 505 |
| 3 | 5.76 | 2.55 | 62.9 | 2.59 | 3.52 | 0.01761566 | 1068 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.085 | 6.5 | 1.5247 / 56.2 | asphere |
| 2 | 57.124 | 18.5 | air | asphere |
| 3 | 47.458 | 1.7 | 2.0027 / 19.3 |  |
| 4 | 30.916 | 2.7 | air |  |
| 5 | 39.283 | 1.7 | 1.5247 / 56.2 | asphere |
| 6 | 19.17 | 17.3 | air | asphere |
| 7 | -58.17 | 5.3 | 1.7725 / 49.6 |  |
| 8 | -113.473 | 0.4 | air |  |
| 9 | 253.543 | 3.1 | 1.699 / 30.1 |  |
| 10 | -483.145 | 1.4 | air |  |
| 11 | -129.073 | 9.6 | 1.7445 / 51.0 |  |
| 12 | 33.83 | 2.5 | air |  |
| 13 | 31.452 | 15 | 1.705 / 33.0 |  |
| 14 | -127.784 | d14 | air |  |
| 15 | 25.905 | 1.8 | 1.7725 / 49.6243 |  |
| 16 | 16.198 | 2.3 | air |  |
| 17 | 30.661 | 8.2 | 1.7635 / 24.7 |  |
| 18 | -300.303 | 1.4 | air |  |
| 19 | -33.951 | 9.4 | 1.497 / 81.6 |  |
| 20 | -24.841 | d20 | air |  |
| 21 | infinity | 4 | air |  |
| 22 | -22.062 | 1.5 | 1.834 / 37.3 |  |
| 23 | 1150.327 | 0.3 | air |  |
| 24 | 19.202 | 4.7 | 1.497 / 81.6 |  |
| 25 | -34.923 | 0.3 | air |  |
| 26 | 37.679 | 1.5 | 1.9229 / 20.9 |  |
| 27 | 18.424 | 0.3 | air |  |
| 28 | 17.061 | 6.4 | 1.4875 / 70.4 | asphere |
| 29 | -20.6 | 24 | air | asphere |
| 30 | infinity | 1.1 | 1.516798 / 64.1983 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2811E-05 | -5.1982E-09 | 5.9241E-14 | 1.2162E-15 | -4.8629E-19 | 6.1699E-23 | 2.323E-28 | -1.0977E-32 | 4.6753E-37 |
| 2 | -3.10576 | -4.0193E-06 | 3.6969E-08 | -3.5718E-11 | 3.0939E-14 | -6.0915E-17 | 6.9092E-20 | -1.3168E-23 | 5.5709E-28 | -6.415E-31 |
| 5 | 0 | 5.8201E-06 | 8.4284E-10 | -1.156E-11 | -5.8624E-15 | 4.548E-19 | 3.8289E-20 | -6.4619E-24 | 1.8923E-26 | 6.4406E-29 |
| 6 | 0.00514 | 2.1932E-05 | -6.6624E-08 | -6.0678E-11 | -1.2044E-13 | 4.6313E-19 | 1.1046E-18 | -3.104E-22 | 5.0674E-24 | -2.8737E-26 |
| 28 | -0.77497 | -2.1349E-05 | 1.3518E-07 | 5.1115E-10 | -7.896E-12 | 0 | 0 | 0 | 0 | 0 |
| 29 | -1.26823 | 2.7354E-05 | 3.5249E-07 | -1.2703E-09 | 1.6861E-11 | -8.4323E-16 | 4.0149E-21 | -1.172E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.127 | printed | Table 5 |
| f_2 | focal length | position 2 | 5.76 | mm | 0.127 | printed | Table 5 |
| f_3 | focal length | position 3 | 5.76 | mm | 0.127 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is sharp over the whole
  field at every position.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies about 80 mm in front of the display (found by ray tracing). The
  printed focal length is the nominal one; it changes by about 1 % with focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
