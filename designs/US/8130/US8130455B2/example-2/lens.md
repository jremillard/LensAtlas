# Miniature camera lens, 4 elements, 5.64 mm, f/2.88

- lens: US8130455B2/example-2
- source: US8130455B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.64
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit, and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
5.64 mm at f/2.88.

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
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.175 | 0.97 | 1.5318 / 56 | element 1, asphere |
| 3 | 122.649 | 0.12 | air | asphere |
| 4 | 6.34 | 0.4 | 1.583 / 30 | element 2, asphere |
| 5 | 2.157 | 1.21 | air | asphere |
| 6 | -26.733 | 1.39 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.546 | 0.48 | air | asphere |
| 8 | -9.606 | 0.5 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.896 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.931334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.43699 | -3.5815E-04 | 1.6135E-03 | 1.5027E-03 | 1.5586E-04 | 0 | 0 |
| 3 | 30 | 1.1786E-02 | 1.7135E-02 | 9.4718E-03 | -2.6634E-03 | 0 | 0 |
| 4 | 7.4875 | -4.4145E-02 | 2.9419E-02 | -4.925E-03 | 6.4643E-03 | -4.4251E-03 | 0 |
| 5 | -2.6561 | -5.9955E-03 | 1.737E-02 | -6.0136E-03 | 4.4566E-03 | -1.7748E-03 | 0 |
| 6 | -30 | -6.7686E-03 | 1.7809E-03 | -1.6667E-04 | 5.5864E-05 | -2.1948E-05 | 0 |
| 7 | -4.3289 | -3.2933E-02 | 1.0621E-02 | -1.6646E-03 | 3.1212E-04 | -3.7925E-05 | 0 |
| 8 | 4.5872 | -2.3064E-02 | 7.5487E-03 | -3.838E-04 | -8.2178E-05 | 1.2549E-05 | -5.334E-07 |
| 9 | -9.1691 | -2.2993E-02 | 4.6131E-03 | -6.3951E-04 | 5.9737E-05 | -2.7859E-06 | 3.6304E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.64 | mm | 0.0226 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.93 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
