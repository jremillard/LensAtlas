# Camera lens, 11 elements, 6.1 mm, f/2.28

- lens: US6400515B1/example-8-lens-table-17
- source: US6400515B1
- example: Example 8 lens table 17, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.28
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus,
and method for converting frame-format in a taking optical system". It has 11 elements and 5
aspheric surfaces. The focal length is 6.1 mm at f/2.28.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.393 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 23.154 | 3.848 | 1.48749 / 70.44 | element 2 |
| 3 | -365.665 | 0.1 | air |  |
| 4 | 17.689 | 0.663 | 1.7545 / 51.57 | element 3 |
| 5 | 50.349 | 0.835 | air |  |
| 6 | -125.878 | 1.2 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 8.661 | 5.379 | air | asphere |
| 8 | -6.344 | 0.743 | 1.7725 / 49.77 | element 5 |
| 9 | 170.925 | 1.109 | 1.8335 / 21 | element 6 |
| 10 | -13.808 | 6.897 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 6.833 | 1.797 | 1.8491 / 33.85 | element 7 |
| 13 | 19.895 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 7.569 | 2.918 | air | asphere |
| 15 | 8.28 | 3.123 | 1.7545 / 51.57 | element 9 |
| 16 | -24.676 | 0.1 | air |  |
| 17 | 68.278 | 1.2 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 6.577 | 0.1 | air | asphere |
| 19 | 6.36 | 5.645 | 1.57545 / 56.48 | element 11 |
| 20 | -56.054 | 2.096 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.857496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.566E-04 | -4.8752E-06 | 3.2922E-08 | 0 |
| 7 | 0 | 1.7663E-04 | 4.6973E-06 | -3.3901E-07 | 0 |
| 14 | 0 | 4.4879E-04 | 1.4888E-05 | -8.5281E-07 | 5.7505E-08 |
| 17 | 0 | 6.2336E-05 | -2.468E-05 | 4.3821E-07 | 0 |
| 18 | 0 | 7.0776E-04 | -2.0433E-05 | 8.023E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.051 | printed | lens table of Example 8 lens table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Misprint corrected: the thickness of surface 4 is printed as 2.663 and taken as 0.663. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
