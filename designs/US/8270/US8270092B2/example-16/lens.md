# Projection zoom lens, 11 elements, 1 to 1.7 mm, f/1.61 to 2.13

- lens: US8270092B2/example-16
- source: US8270092B2
- example: Example 16, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.7
- f_number: 1.61 to 2.13
- half_field_deg: 31.2 to 19.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.7 mm at
f/1.61 to 2.13, with a half field of 31.2 to 19.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.61 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.61 | 31.2 | 1.502 | 1.546 | 0.249 | 0.024 | 0.008345723 | 123.894 |
| 2 | 1.4 | not given | not given | 0.849 | 1.078 | 0.82 | 0.584 | 0.001026062 | 173.452 |
| 3 | 1.7 | 2.13 | 19.4 | 0.598 | 0.593 | 1.166 | 0.974 | 1.67026e-05 | 210.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.13 | 0.196 | 1.491 / 57.6 | asphere |
| 2 | -20.393 | 0.57 | air | asphere |
| 3 | -3.414 | 0.083 | 1.623 / 58.2 |  |
| 4 | 1.687 | d4 | air |  |
| 5 | 16.348 | 0.276 | 1.8061 / 40.9 |  |
| 6 | -4.241 | 0.011 | air |  |
| 7 | 1.892 | 0.209 | 1.7725 / 49.6 |  |
| 8 | 3.502 | d8 | air |  |
| 9 | 2.125 | 0.241 | 1.5163 / 64.1 |  |
| 10 | -16.147 | d10 | air |  |
| 11 | -2.567 | 0.052 | 1.8052 / 25.4 |  |
| 12 | 1.981 | 0.075 | air |  |
| 13 | infinity | 0.163 | 1.7725 / 49.6 |  |
| 14 | -1.828 | 0.087 | air |  |
| 15 | -0.939 | 0.077 | 1.7552 / 27.5 |  |
| 16 | 3.265 | 0.419 | 1.623 / 58.2 |  |
| 17 | -1.362 | 0.017 | air |  |
| 18 | 10.72 | 0.27 | 1.8052 / 25.4 |  |
| 19 | -2.737 | d19 | air |  |
| 20 | 2.853 | 0.387 | 1.4875 / 70.2 |  |
| 21 | -3.702 | 0.628 | air |  |
| 22 | infinity | 1.265 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -76.1023 | -3.8294E-02 | 9.6886E-01 | -1.9929E+00 | 1.7476E+00 | -4.5848E-01 | -2.9598E-01 | 1.5546E-01 | 5.3358E-02 | -2.3632E-02 | -1.6434E-02 | 4.7602E-03 | 1.5136E-03 |
| 2 | -78.3999 | 2.0849E-01 | 1.1959E-01 | -8.7291E-03 | -9.4735E-01 | 9.8503E-01 | 2.1373E-01 | -5.0353E-01 | -7.3261E-02 | 9.2026E-02 | 8.2467E-02 | -1.9196E-02 | -1.3168E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 31 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 31 |
| f_3 | focal length | position 3 | 1.7 | mm | 0.0068 | printed | Table 31 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
