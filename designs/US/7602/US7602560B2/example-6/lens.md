# Miniature camera lens, 3 elements, 2.81 mm, f/2.88

- lens: US7602560B2/example-6
- source: US7602560B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.81 mm at f/2.88.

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
| 1 | infinity | -0.13 | air | stop in the patent, stop |
| 2 | 0.877 | 0.63 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 1.53 | 0.28 | air | 2 in the patent, asphere |
| 4 | -8.589 | 0.51 | 1.80518 / 25.4 | 3 in the patent, element 2, asphere |
| 5 | 4.626 | 0.22 | air | 4 in the patent, asphere |
| 6 | 1.639 | 0.82 | 1.58913 / 61.2 | 5 in the patent, element 3, asphere |
| 7 | 2.894 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.186642 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5561 | 2.9416E-01 | 4.7112E-01 | -1.579001E+00 | 4.4991E+00 | -2.8412E+00 | 0 |
| 3 | 6.1732 | 8.162E-03 | -6.5049E-01 | 7.4033E+00 | -3.7349E+01 | 7.1823E+01 | 0 |
| 4 | 30 | -2.7495E-01 | -6.1904E-01 | 4.2608E+00 | -1.4797E+01 | 9.3651E+00 | 0 |
| 5 | 9.3248 | -5.0168E-01 | 8.8234E-01 | -9.9633E-01 | 5.6888E-01 | -1.1801E-01 | 0 |
| 6 | -12.286 | -2.5588E-01 | 1.3482E-01 | 1.3386E-02 | -3.0946E-02 | 9.3373E-03 | -8.0268E-04 |
| 7 | -9.6224 | -1.2914E-01 | 5.7618E-03 | 9.8605E-03 | -7.0953E-03 | 2.0401E-03 | -1.2554E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.19 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
