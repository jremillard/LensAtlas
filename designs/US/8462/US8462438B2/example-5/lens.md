# Projection lens, 7 elements, 1 mm, f/1.4

- lens: US8462438B2/example-5
- source: US8462438B2
- example: Example 5, in text.md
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
| 1 | 2.192 | 0.09 | 1.5163 / 64.1 |  |
| 2 | 0.956 | 0.31 | air |  |
| 3 | 2.123 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 0.929 | 1.19 | air | asphere |
| 5 | infinity | 0.18 | air | mask, stop |
| 6 | 1.843 | 0.27 | 1.7234 / 38.0 |  |
| 7 | -8.169 | 1.29 | air |  |
| 8 | -1.022 | 0.06 | 1.7847 / 25.7 |  |
| 9 | 3.347 | 0.03 | air |  |
| 10 | 5.695 | 0.45 | 1.6031 / 60.6 |  |
| 11 | -1.23 | 0.12 | air |  |
| 12 | 2.407 | 0.55 | 1.4875 / 70.2 |  |
| 13 | -1.988 | 0.01 | air |  |
| 14 | 1.858 | 0.26 | 1.491 / 57.6 | asphere |
| 15 | 4.989 | 0.57 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.01438669 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.9105E-02 | 1.7217E-01 | -6.1172E-01 | 1.0376E+00 | -7.6001E-02 | -9.0619E-01 | -5.6833E-01 | 6.0589E-01 | 1.3695E+00 | 4.157E-01 | -1.7734E+00 | 2.1689E-01 |
| 4 | 0 | -1.9138E-02 | -2.5451E-01 | 5.4005E-01 | -9.3507E-01 | 7.8749E-02 | 9.0565E-01 | 1.8419E-01 | -1.7284E+00 | -2.2616E+00 | 2.0639E+00 | 8.6452E+00 | -8.8594E+00 |
| 14 | 0 | 0 | -1.8829E-02 | -9.0656E-02 | 5.1486E-03 | -2.7515E-03 | -3.3345E-02 | -4.2242E-02 | 1.2658E-02 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 1.1233E-02 | -6.8991E-02 | -6.5641E-02 | 6.4661E-02 | -4.3443E-02 | -3.9083E-02 | 2.3082E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
