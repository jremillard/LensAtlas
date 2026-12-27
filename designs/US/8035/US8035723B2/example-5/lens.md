# Miniature camera lens, 5 elements, 5.77 mm

- lens: US8035723B2/example-5
- source: US8035723B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 8 aspheric surfaces. The focal length
is 5.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 2.329 | 0.99 | 1.497 / 81 | element 1 |
| 3 | 37.946 | 0.2 | air |  |
| 4 | 3.101 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.061 | 0.87 | air | asphere |
| 6 | -9.283 | 0.5 | 1.5447 / 56.2 | element 3, asphere |
| 7 | 21.886 | 0.23 | air | asphere |
| 8 | 6.108 | 1.43 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -2.523 | 0.8 | air | asphere |
| 10 | -2.857 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 5.044 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.230211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 1.6136 | -4.9199E-02 | 0 | -8.7208E-03 | 2.3983E-03 | -6.2276E-04 | 2.5973E-05 |
| 5 | -3.0823 | 7.1074E-04 | 1.3793E-02 | -7.2002E-03 | 6.3443E-03 | -2.6787E-03 | 4.2393E-04 |
| 6 | -30 | -4.3396E-02 | 2.3275E-03 | 2.6839E-03 | 8.6392E-04 | 6.9765E-04 | -2.418E-04 |
| 7 | -30 | -7.4959E-02 | 1.0109E-02 | -2.6199E-04 | 7.3873E-04 | 2.1845E-04 | -8.5434E-05 |
| 8 | -1.8613 | -3.3465E-02 | 8.5736E-05 | -1.4325E-03 | -7.0144E-05 | -2.8393E-05 | 2.374E-06 |
| 9 | -7.0987 | -2.7789E-02 | 8.9909E-03 | -2.5339E-03 | 3.7953E-04 | -1.2827E-05 | -9.9E-07 |
| 10 | -1.8307 | -3.6272E-02 | 9.0771E-03 | -4.383E-04 | -1.9921E-04 | 3.7408E-05 | -1.894E-06 |
| 11 | -30 | -3.0376E-02 | 5.4714E-03 | -8.5228E-04 | 8.5435E-05 | -5.589E-06 | 1.76E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.77 | mm | 0.0231 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.23 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
