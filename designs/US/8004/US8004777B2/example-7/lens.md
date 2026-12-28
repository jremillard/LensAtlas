# Miniature camera lens, 4 elements, 3.43 mm, f/2.88

- lens: US8004777B2/example-7
- source: US8004777B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.43 mm at f/2.88.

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
| 2 | 2.846 | 0.54 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -2.707 | 0.05 | air | asphere |
| 4 | 2.04 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.105 | 0.431 | air | asphere |
| 6 | -2.79 | 0.485 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.515 | 0.812 | air | asphere |
| 8 | 2.119 | 0.4 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.16 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.287206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -5.25611 | -5.26585E-02 | -1.13497E-01 | 1.00133E-01 | -2.27626E-01 | 0 |
| 3 | -0.0468074 | -7.92344E-02 | -1.08143E-03 | 3.54004E-02 | -1.68299E-01 | 0 |
| 4 | -7.86763 | -2.21273E-02 | 4.35334E-02 | 5.65259E-02 | -7.34349E-02 | 0 |
| 5 | -2.04449 | -4.75591E-03 | 3.81257E-02 | 6.31017E-02 | -7.02867E-02 | 0 |
| 6 | -1.44366 | 1.2821E-01 | 1.26354E-02 | 1.5511E-01 | -1.22625E-01 | 0 |
| 7 | -1.93965 | 2.08326E-02 | 3.95803E-02 | 7.05336E-02 | 1.71742E-03 | -2.8123E-02 |
| 8 | -30 | -1.49172E-01 | 8.6536E-02 | -2.8572E-02 | 5.63628E-03 | -4.85553E-04 |
| 9 | -6.41147 | -1.16228E-01 | 4.78742E-02 | -1.38823E-02 | 1.87857E-03 | -9.2753E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
