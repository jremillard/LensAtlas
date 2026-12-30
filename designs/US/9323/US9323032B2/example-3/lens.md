# Projection zoom lens, 8 elements, 1 to 1.15 mm

- lens: US9323032B2/example-3
- source: US9323032B2
- example: Example 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Variable magnification projection optical system
and projection display apparatus". It has 8 elements with 4 aspheric surfaces. The focal length is 1
to 1.15 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d17 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.277 | 0.247 | 0.6198868 | 93.966 |
| 2 | 1.1 | not given | not given | 0.806 | 0.129 | 0.6199101 | 93.966 |
| 3 | 1.15 | not given | not given | 1.035 | 0.07 | 0.6203386 | 93.966 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.199 | 0.159 | 1.491 / 57.58 | asphere |
| 2 | 8.146 | 0.315 | air | asphere |
| 3 | -3.3 | 0.063 | 1.5163 / 64.14 |  |
| 4 | 1.22 | 0.81 | air |  |
| 5 | 3.251 | 0.228 | 1.7234 / 37.95 |  |
| 6 | -3.541 | 2.049 | air |  |
| 7 | 6.691 | 0.056 | 1.7552 / 27.51 |  |
| 8 | 1.273 | 0.006 | air |  |
| 9 | 1.287 | 0.297 | 1.6204 / 60.29 |  |
| 10 | -2.393 | d10 | air |  |
| 11 | -2.974 | 0.152 | 1.491 / 57.58 | asphere |
| 12 | -2.651 | 0.245 | air | asphere |
| 13 | -1.649 | 0.086 | 1.5673 / 42.82 |  |
| 14 | 1.455 | 0.595 | 1.713 / 53.87 |  |
| 15 | -1.322 | d15 | air |  |
| 16 | infinity | 1.336 | 1.5163 / 64.14 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1885 | 2.48683E-02 | 1.30403E+00 | -1.76482E+00 | 1.96229E+00 | -2.3108E+00 | 1.02141E+00 | 1.53877E+00 | 1.53443E-02 | -7.30822E+00 | 1.19349E+01 | -5.34318E+00 | -4.67198E+00 | 5.72175E+00 | -1.6176E+00 |
| 2 | 89 | 5.88295E-02 | 7.92886E-01 | 9.58048E-01 | -2.68251E+00 | -1.54192E+01 | 8.31045E+01 | -1.57922E+02 | 9.12412E+01 | 1.41964E+02 | -3.0462E+02 | 2.57845E+02 | -1.46943E+02 | 7.51502E+01 | -2.35592E+01 |
| 11 | 0 | 0 | 3.46835E-01 | 2.15453E-01 | -2.32842E-02 | 8.16848E-02 | -1.43548E-01 | -5.43552E-01 | -9.23776E-01 | -7.1884E-01 | 1.30299E+00 | 8.96293E+00 | -1.15975E+01 | -7.32479E+00 | 1.43893E+01 |
| 12 | 0 | 0 | 5.21342E-01 | 1.80259E-01 | 8.59877E-02 | 3.97382E-01 | 2.16666E-01 | -9.1925E-01 | -1.86954E+00 | -6.10161E-01 | 4.19663E+00 | 6.20941E+00 | -1.58444E+01 | 8.51614E+00 | 1.8921E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 7 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
