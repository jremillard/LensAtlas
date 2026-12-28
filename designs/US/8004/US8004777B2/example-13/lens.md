# Miniature camera lens, 4 elements, 4.18 mm, f/2.88

- lens: US8004777B2/example-13
- source: US8004777B2
- example: Example 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
4.18 mm at f/2.88.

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
| 2 | 1.814 | 0.811 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -4.731 | 0.051 | air | asphere |
| 4 | -65.433 | 0.35 | 1.583 / 30 | element 2, asphere |
| 5 | 1.957 | 0.528 | air | asphere |
| 6 | -12.634 | 0.721 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -2.273 | 0.889 | air | asphere |
| 8 | 1.649 | 0.413 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.917 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.404713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.416787 | -4.20004E-03 | -1.04883E-02 | 3.49395E-03 | 5.07477E-03 | 0 |
| 3 | -9.68075 | 5.38302E-02 | 3.28875E-02 | -3.64332E-02 | 3.05443E-02 | 0 |
| 4 | 30 | -2.01285E-02 | 5.33428E-02 | 1.94122E-02 | -1.76511E-02 | 0 |
| 5 | -3.90917 | -3.16653E-03 | 2.55808E-02 | 2.25365E-02 | -9.17007E-03 | 0 |
| 6 | 15.547 | 8.1975E-03 | -4.21175E-03 | 1.05535E-02 | -8.42634E-03 | 2.0734E-03 |
| 7 | 0.0658354 | 1.1204E-02 | 1.41856E-02 | 3.03431E-03 | 1.2248E-03 | -8.78643E-04 |
| 8 | -16.4869 | -1.5297E-01 | 4.81927E-02 | -6.40047E-03 | 3.88379E-04 | -8.60826E-06 |
| 9 | -5.84554 | -7.4157E-02 | 1.80952E-02 | -3.3514E-03 | 3.78695E-04 | -1.7994E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 2.84 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
