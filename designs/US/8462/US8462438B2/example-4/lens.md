# Projection lens, 7 elements, 1 mm, f/1.4

- lens: US8462438B2/example-4
- source: US8462438B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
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
apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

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
| 1 | 2.075 | 0.09 | 1.5163 / 64.1 |  |
| 2 | 0.94 | 0.34 | air |  |
| 3 | 2.915 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 1.049 | 1.13 | air | asphere |
| 5 | infinity | 0.21 | air | mask, stop |
| 6 | 1.744 | 0.29 | 1.7234 / 38.0 |  |
| 7 | -8.405 | 1.21 | air |  |
| 8 | -1.01 | 0.06 | 1.8052 / 25.4 |  |
| 9 | 3.053 | 0.02 | air |  |
| 10 | 4.843 | 0.43 | 1.6031 / 60.6 |  |
| 11 | -1.212 | 0.19 | air |  |
| 12 | 2.456 | 0.55 | 1.4875 / 70.2 |  |
| 13 | -1.924 | 0.01 | air |  |
| 14 | 1.801 | 0.27 | 1.491 / 57.6 | asphere |
| 15 | 4.989 | 0.55 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.008502425 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.5553E-02 | 3.2388E-01 | -3.6621E-01 | 2.1686E-01 | -3.3163E-02 | -5.856E-02 | -4.2026E-02 | 3.046E-02 | 1.3276E-01 | 1.6897E-01 | 3.4396E-02 | -3.7377E-01 |
| 4 | 0 | -5.6558E-02 | 2.384E-01 | -2.898E-01 | -1.389E-01 | 1.6183E-01 | -3.8183E-02 | -1.0659E-01 | -4.1166E-02 | 9.6265E-02 | 2.8088E-01 | 2.5612E-01 | -1.083E+00 |
| 14 | 0 | 0 | -3.9005E-02 | -5.39E-02 | 1.4388E-03 | -4.3694E-02 | -4.1959E-02 | 1.2586E-02 | -1.658E-02 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | -1.6441E-02 | -3.7355E-03 | -1.0696E-01 | 2.9177E-02 | -2.8975E-02 | 2.5934E-03 | -2.122E-03 | 0 | 0 | 0 | 0 |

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
