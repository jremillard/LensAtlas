# Projection lens, 7 elements, 1 mm, f/1.5

- lens: US8462438B2/example-7
- source: US8462438B2
- example: Example 7, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.5.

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
| 1 | 2.537 | 0.09 | 1.5163 / 64.1 |  |
| 2 | 0.949 | 0.26 | air |  |
| 3 | 1.895 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 0.915 | 1.23 | air | asphere |
| 5 | infinity | 0.15 | air | mask, stop |
| 6 | 1.734 | 0.25 | 1.7234 / 38.0 |  |
| 7 | -9.756 | 1.3 | air |  |
| 8 | -0.973 | 0.05 | 1.7847 / 25.7 |  |
| 9 | 3.14 | 0.02 | air |  |
| 10 | 4.255 | 0.43 | 1.5163 / 64.1 |  |
| 11 | -1.179 | 0.05 | air |  |
| 12 | 3.149 | 0.45 | 1.5163 / 64.1 |  |
| 13 | -1.922 | 0.06 | air |  |
| 14 | 1.947 | 0.34 | 1.491 / 57.6 | asphere |
| 15 | infinity | 0.6 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.01583039 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.7473E-02 | 2.4976E-01 | -6.6311E-01 | 1.1035E+00 | -2.3406E-01 | -8.4397E-01 | -4.4497E-01 | 6.4523E-01 | 1.3249E+00 | 3.4912E-01 | -1.8105E+00 | 1.8501E-01 |
| 4 | 0 | -1.8601E-02 | -2.3847E-01 | 7.407E-01 | -1.3877E+00 | 3.1751E-01 | 1.0491E+00 | 1.6945E-01 | -1.772E+00 | -2.2983E+00 | 1.9805E+00 | 8.4736E+00 | -8.8891E+00 |
| 14 | 0 | 0 | 1.3495E-02 | -1.2666E-01 | 1.1732E-01 | 1.5499E-03 | -5.6861E-02 | -3.833E-02 | 5.1424E-02 | 8.0216E-03 | 1.3279E-02 | 3.0333E-03 | 2.4916E-03 |
| 15 | 0 | 0 | 3.8096E-02 | -8.9105E-02 | 4.0479E-02 | 6.8813E-02 | -7.1902E-02 | -3.515E-02 | 5.4687E-02 | 1.1125E-02 | 9.9649E-03 | 3.0411E-03 | 2.2449E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
