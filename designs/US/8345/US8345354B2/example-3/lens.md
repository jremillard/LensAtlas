# Projection lens, 6 elements, 1 mm, f/1.4

- lens: US8345354B2/example-3
- source: US8345354B2
- example: Example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 6 elements with 6 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.799 | 0.16 | 1.491 / 57.6 | asphere |
| 2 | 0.624 | 1.65 | air | asphere |
| 3 | infinity | 0.1 | air | mask, stop |
| 4 | 2.129 | 0.29 | 1.6762 / 37.3 |  |
| 5 | -5.432 | 1.48 | air |  |
| 6 | -1.025 | 0.06 | 1.7847 / 26.3 |  |
| 7 | 3.441 | 0.02 | air |  |
| 8 | 4.721 | 0.38 | 1.4875 / 70.2 |  |
| 9 | -1.321 | 0.01 | air |  |
| 10 | 2.702 | 0.67 | 1.5365 / 63.6 | asphere |
| 11 | -1.575 | 0.01 | air | asphere |
| 12 | 2.338 | 0.27 | 1.491 / 57.6 | asphere |
| 13 | 18.886 | 0.67 | air | asphere |
| 14 | infinity | 1.63 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | -0.005171954 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.487622E-01 | 1.061826E-01 | -7.772136E-01 | 1.423734E+00 | -1.743163E-02 | -2.2373E+00 | 2.239019E+00 | -7.420469E-01 | 1.481514E-02 | 8.135563E-03 | 3.854889E-03 | 1.673169E-03 |
| 2 | -1 | -1.423979E-01 | 3.566732E-02 | -7.013887E-02 | -3.815753E-01 | 1.334069E+00 | 1.091733E+00 | -4.788826E+00 | 3.174417E+00 | -1.309581E-01 | -6.905135E-02 | -3.319774E-02 | -1.502757E-02 |
| 10 | 0 | 0 | 5.367273E-03 | -1.559597E-04 | -3.50536E-03 | -2.353013E-03 | 9.284561E-05 | 7.031417E-04 | 3.455935E-04 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 1.018729E-02 | 2.04833E-03 | 4.043884E-03 | 3.421017E-03 | 7.978354E-04 | -2.600831E-04 | -2.663107E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | -5.210003E-02 | 3.392131E-02 | -4.385224E-02 | -4.416626E-03 | -2.005016E-02 | -1.524929E-04 | -2.622061E-02 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | -1.479955E-02 | 6.295582E-02 | -5.665995E-02 | -5.949194E-03 | -3.381479E-02 | -2.243328E-03 | 4.65515E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
