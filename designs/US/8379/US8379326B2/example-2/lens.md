# Wide-angle lens, 4 elements, 0.785 mm

- lens: US8379326B2/example-2
- source: US8379326B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.785
- f_number: not given
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.785 mm, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3871 | 1.1 | 1.7762 / 49.6 | element 1 |
| 2 | 4.2987 | 2 | air |  |
| 3 | 15.6586 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | 1.1349 | 0.4439 | air | asphere |
| 5 | 1.7264 | 2.3112 | 1.61965 / 25.5 | element 3, asphere |
| 6 | 46.7464 | 0.2122 | air | asphere |
| 7 | infinity | 0.2529 | air | stop |
| 8 | -3.2626 | 1.6875 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.7205 | 1.819247 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A10 |
|---|---|---|---|
| 3 | -1 | 3E+00 | 0 |
| 4 | -1 | -1.09473E-01 | 0 |
| 5 | -1 | 1.03196E-01 | 0 |
| 6 | -1 | 1.86366E-01 | 0 |
| 8 | -1 | 2.9726E-02 | 0 |
| 9 | -1 | 5.32974E-01 | -2E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.785 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
