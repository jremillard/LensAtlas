# Miniature camera lens, 3 elements, 2.79 mm, f/2.88

- lens: US7602560B2/example-7
- source: US7602560B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.79 mm at f/2.88.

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
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 0.93 | 0.58 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 1.456 | 0.51 | air | 2 in the patent, asphere |
| 4 | 11.508 | 0.65 | 1.58913 / 61.2 | 3 in the patent, element 2, asphere |
| 5 | 3.41 | 0.2 | air | 4 in the patent, asphere |
| 6 | 1.344 | 0.62 | 1.58913 / 61.2 | 5 in the patent, element 3, asphere |
| 7 | 1.449 | 0.28 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.095007 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4835 | 3.6709E-01 | 7.678E-01 | -4.8056E+00 | 1.6643E+01 | -2.164E+01 | 0 |
| 3 | 1.5593 | 1.902E-01 | 1.1263E+00 | -8.3414E+00 | 4.148E+01 | -5.8489E+01 | 0 |
| 4 | 19.372 | -1.2032E-01 | 1.1032E-01 | -5.9089E-01 | 7.0145E-01 | -1.7506E-01 | 0 |
| 5 | -20.73 | -2.9515E-01 | 3.6389E-01 | -4.1975E-01 | 1.9781E-01 | -3.2785E-02 | 0 |
| 6 | -10.814 | -9.4707E-02 | -1.7183E-01 | 1.2175E-01 | -3.3532E-02 | -1.9614E-02 | 6.6223E-03 |
| 7 | -10.439 | -2.2606E-02 | -7.9629E-02 | 2.4979E-02 | -3.8435E-03 | 2.2993E-03 | -7.5329E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.09 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
