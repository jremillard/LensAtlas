# Wide-angle lens, 5 elements, 0.7 mm, f/2.04

- lens: US10107993B2/example-8
- source: US10107993B2
- example: Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 2.04
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 5 elements and 8 aspheric surfaces. The focal length is 0.7 mm at
f/2.04, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.416 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 3.953 | 3.43 | air |  |
| 3 | 43.521 | 1.76 | 1.52559 / 56.45 | element 2, asphere |
| 4 | 1.544 | 1.6 | air | asphere |
| 5 | 6.852 | 2.3 | 1.61421 / 25.6 | element 3, asphere |
| 6 | -4.134 | 2.18 | air | asphere |
| 7 | infinity | 0.32 | air | stop |
| 8 | 3.09 | 1.8 | 1.52559 / 56.45 | element 4, asphere |
| 9 | -1.19 | 0.2 | air | asphere |
| 10 | -4.302 | 0.7 | 1.61421 / 25.6 | element 5, asphere |
| 11 | 12.162 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.28114E-02 | -2.02022E-03 | 1.16923E-04 | -2.48116E-06 |
| 4 | -0.754 | 5.39837E-03 | -8.85606E-03 | 1.10633E-03 | -6.18777E-05 |
| 5 | 0 | 2.98401E-03 | 9.43212E-04 | -1.72887E-04 | 3.47897E-06 |
| 6 | 0 | 1.26769E-02 | -1.06519E-03 | 3.01848E-05 | -4.69167E-07 |
| 8 | 0 | -2.98223E-02 | -4.85028E-03 | 1.79517E-02 | -2.32426E-03 |
| 9 | -0.772 | 9.59927E-02 | -2.25784E-02 | -1.94755E-02 | 1.2964E-02 |
| 10 | 0 | 2.43671E-02 | -3.31337E-02 | -1.38058E-02 | 8.27829E-03 |
| 11 | 0 | 2.57114E-02 | -3.06656E-02 | 4.72342E-03 | 2.58777E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 1.802 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
