# Miniature camera lens, 4 elements, 4.27 mm, f/2.6

- lens: US9134509B2/example-3
- source: US9134509B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.6
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.27 mm at f/2.6, with a half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.841 | 0.283 | 1.5351 / 56.1 | element 1, asphere |
| 2 | -2.275 | 0.03 | air | asphere |
| 3 | 1.612 | 0.731 | 1.5351 / 56.1 | element 2, stop, asphere |
| 4 | 12.456 | 0.744 | air | asphere |
| 5 | -0.595 | 0.279 | 1.6142 / 26 | element 3, asphere |
| 6 | -0.896 | 0.049 | air | asphere |
| 7 | 2.834 | 0.717 | 1.5351 / 56.1 | element 4, asphere |
| 8 | -42.258 | 0.2 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 10 | infinity | 2.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.028 | -1.368E-02 | 2.243E-04 | 1.364E-03 | -3.756E-04 | 0 | 0 | 0 |
| 2 | 0 | 5.574E-02 | -1.664E-02 | 6.089E-03 | -1.039E-03 | 0 | 0 | 0 |
| 3 | -3.517 | 4.452E-02 | 1.212E-02 | -9.505E-04 | -3.473E-02 | 0 | 0 | 0 |
| 4 | 0 | -6.907E-02 | -7.243E-02 | 7.723E-02 | -5.968E-02 | 0 | 0 | 0 |
| 5 | -2.449 | -4.983E-01 | 6.631E-01 | 6.554E-01 | -1.613E+00 | 4.92E-01 | 6.196E-01 | -3.522E-01 |
| 6 | -0.7641 | 6.518E-02 | 2.913E-01 | 1.664E-01 | -3.389E-01 | 1.112E-01 | 3.184E-02 | -1.815E-02 |
| 7 | -72.28 | 1.382E-02 | 6.767E-03 | -6.192E-03 | 1.814E-03 | 7.064E-05 | -1.193E-04 | 1.486E-05 |
| 8 | 0 | -3.591E-02 | 2.46E-02 | -8.341E-03 | 7.94E-04 | 2.388E-04 | -4.123E-05 | -6.893E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
