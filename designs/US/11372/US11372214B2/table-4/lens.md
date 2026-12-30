# Wide-angle lens, 6 elements, 2.018 mm, f/2.04

- lens: US11372214B2/table-4
- source: US11372214B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.018
- f_number: 2.04
- half_field_deg: 63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 2.018 mm at f/2.04, with a half field of 63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Half field: 63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.65117 | 0.833 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -3.76272 | 0.798 | air | asphere |
| 3 | -3.97329 | 0.375 | 1.6713 / 19.24 | element 2, asphere |
| 4 | -3.47482 | 0.337 | air | asphere |
| 5 | infinity | -0.046 | air | stop |
| 6 | 3.04673 | 0.725 | 1.5267 / 76.90 | element 3, asphere |
| 7 | -2.52803 | 0.162 | air | asphere |
| 8 | 4.34095 | 0.23 | 1.6713 / 19.24 | element 4, asphere |
| 9 | 2.34646 | 0.38 | air | asphere |
| 10 | -2.75911 | 0.71 | 1.5439 / 55.95 | element 5, asphere |
| 11 | -0.77308 | 0.05 | air | asphere |
| 12 | 1.21172 | 0.3 | 1.6150 / 25.92 | element 6, asphere |
| 13 | 0.57775 | 0.346 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.729 | 1.092E-01 | -4.385E-02 | 1.542E-02 | -3.783E-03 | 5.941E-04 | -5.245E-05 | 1.934E-06 |
| 2 | -18.54 | 1.036E-01 | 8.505E-03 | -7.381E-02 | 9.84E-02 | -6.31E-02 | 2.094E-02 | -2.807E-03 |
| 3 | -0.7543 | 4.812E-02 | -1.193E-01 | 2.153E-01 | -2.508E-01 | 1.673E-01 | -6.072E-02 | 9.454E-03 |
| 4 | -16.77 | 1.046E-02 | -5.614E-02 | 1.397E-01 | -2.013E-01 | 1.459E-01 | -4.924E-02 | 6.168E-03 |
| 6 | 0 | 5.882E-02 | -1.03E-01 | 4.386E-01 | -1.955E+00 | 3.948E+00 | -3.575E+00 | 8.594E-01 |
| 7 | -1.281 | -9.966E-02 | 1.326E-01 | -3.616E-01 | 1.089E+00 | -2.582E+00 | 2.668E+00 | -1.03E+00 |
| 8 | -12.02 | -2.744E-01 | 7.403E-02 | 2.186E-01 | -7.752E-01 | 1.442E+00 | -1.609E+00 | 6.623E-01 |
| 9 | -11.56 | -9.221E-02 | 9.499E-03 | 3.385E-02 | 5.094E-02 | -1.398E-01 | 9.124E-02 | -2.026E-02 |
| 10 | -8.392 | 8.239E-02 | -2.628E-01 | 6.456E-01 | -8.283E-01 | 6.063E-01 | -2.451E-01 | 4.078E-02 |
| 11 | -2.332 | 6.203E-02 | -1.712E-01 | 3.792E-02 | 2.611E-01 | -2.489E-01 | 8.423E-02 | -9.809E-03 |
| 12 | -15.45 | -1.195E-01 | -7.327E-02 | 8.995E-02 | -3.35E-02 | 6.082E-03 | -5.364E-04 | 1.753E-05 |
| 13 | -4.439 | -1.461E-01 | 7.135E-02 | -2.996E-02 | 9.678E-03 | -2.124E-03 | 2.668E-04 | -1.393E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.018 | mm | 0.00807 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
