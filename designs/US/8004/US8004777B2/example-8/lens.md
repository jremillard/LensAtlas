# Miniature camera lens, 4 elements, 2.8 mm, f/2.88

- lens: US8004777B2/example-8
- source: US8004777B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 2.8
mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.618 | 0.581 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -1.297 | 0.05 | air | asphere |
| 4 | 148.369 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.034 | 0.351 | air | asphere |
| 6 | -1.327 | 0.489 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -0.895 | 0.39 | air | asphere |
| 8 | 1.54 | 0.4 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.803 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.389581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -17.1126 | -1.61449E-01 | -2.75515E-02 | -1.17995E+00 | 9.40235E-01 | 0 |
| 3 | -0.81581 | -1.33769E-01 | -2.49984E-02 | -1.41487E-02 | -5.83369E-01 | 0 |
| 4 | -30 | -1.52548E-01 | 1.661E-01 | -2.69768E-02 | -5.12867E-02 | 0 |
| 5 | -3.09446 | -8.14151E-02 | -3.91576E-02 | 9.42249E-02 | -1.55909E-01 | 0 |
| 6 | -1.26418 | 1.67816E-01 | 1.39863E-01 | 1.45164E-01 | -2.99909E-01 | 0 |
| 7 | -2.15444 | -5.75078E-02 | 1.20401E-01 | 2.13831E-01 | 5.70788E-02 | -1.35362E-01 |
| 8 | -12.066 | -1.7249E-01 | 8.57251E-02 | -2.76648E-02 | 6.00163E-03 | -5.73111E-04 |
| 9 | -4.69239 | -1.24754E-01 | 5.10163E-02 | -1.44935E-02 | 2.05777E-03 | -1.35338E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.39 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
