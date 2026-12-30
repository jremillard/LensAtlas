# Projection lens, 6 elements, 1 mm, f/1.4

- lens: US8345354B2/example-4
- source: US8345354B2
- example: Example 4, in text.md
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
apparatus". It has 6 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.791 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.548 | 1.21 | air | asphere |
| 3 | 3.267 | 0.26 | 1.7495 / 35.3 |  |
| 4 | -4.447 | 0.3 | air |  |
| 5 | infinity | 1.58 | air | mask, stop |
| 6 | -1.863 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 2.955 | 0.04 | air |  |
| 8 | 6.889 | 0.41 | 1.5891 / 61.1 |  |
| 9 | -1.511 | 0.01 | air |  |
| 10 | 2.365 | 0.57 | 1.4875 / 70.2 |  |
| 11 | -1.902 | 0.01 | air |  |
| 12 | 1.882 | 0.28 | 1.491 / 57.6 | asphere |
| 13 | 5.371 | 0.55 | air | asphere |
| 14 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | -9.4503e-06 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.468749E-01 | 9.824468E-02 | -9.596039E-01 | 1.934428E+00 | -2.892073E-02 | -3.368592E+00 | 3.533816E+00 | -1.243486E+00 | 2.942689E-02 | 1.78031E-02 | 9.148347E-03 | 4.276213E-03 |
| 2 | -1 | -2.520147E-01 | 3.742659E-02 | -7.120096E-02 | -5.156327E-01 | 1.881388E+00 | 1.64429E+00 | -7.581279E+00 | 5.296253E+00 | -2.618076E-01 | -1.503497E-01 | -7.790301E-02 | -3.779649E-02 |
| 12 | 0 | 0 | -6.283461E-02 | 3.795817E-02 | -5.756677E-02 | -7.368125E-03 | -3.081068E-02 | 2.564384E-03 | -3.928465E-02 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | -5.997172E-02 | 7.092891E-02 | -8.315592E-02 | -9.31925E-03 | -4.649441E-02 | -4.620353E-04 | 2.063738E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
