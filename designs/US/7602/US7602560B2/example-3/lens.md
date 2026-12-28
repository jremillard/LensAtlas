# Miniature camera lens, 3 elements, 2.84 mm, f/2.88

- lens: US7602560B2/example-3
- source: US7602560B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.84 mm at f/2.88.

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
| 2 | 0.908 | 0.58 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 1.364 | 0.36 | air | 2 in the patent, asphere |
| 4 | 6.86 | 0.51 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | 1.876 | 0.2 | air | 4 in the patent, asphere |
| 6 | 1.282 | 0.81 | 1.5318 / 56 | 5 in the patent, element 3, asphere |
| 7 | 2.407 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.196141 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.0317 | 3.4889E-01 | 5.8841E-01 | -4.4796E+00 | 1.9493E+01 | -2.8479E+01 |
| 3 | 1.2907 | 7.8007E-02 | 2.1162E+00 | -1.5228E+01 | 6.9122E+01 | -9.62E+01 |
| 4 | 19.624 | -3.7559E-01 | 9.2259E-01 | -2.9172E+00 | 3.8301E+00 | -1.2864E+00 |
| 5 | -30 | -3.0191E-01 | 6.5971E-01 | -1.017E+00 | 7.8018E-01 | -2.3788E-01 |
| 6 | -10.702 | -1.9765E-01 | 1.2211E-01 | -4.8947E-02 | -4.2835E-03 | 3.7402E-03 |
| 7 | -21.83 | -5.9547E-02 | -3.5114E-02 | 1.7382E-02 | -1.9007E-03 | -7.5319E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
