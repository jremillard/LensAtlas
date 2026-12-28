# Miniature camera lens, 3 elements, 4.05 mm, f/3.6

- lens: US7218461B2/example-6
- source: US7218461B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 4.05 mm at f/3.6.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.014 | 1.11 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 3.211 | 0.11 | air | asphere |
| 3 | infinity | 0.48 | air | stop in the patent, stop |
| 4 | -0.857 | 1.07 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.092 | 0.1 | air | 4 in the patent, asphere |
| 6 | -4.435 | 0.9 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -299.633 | 0.2 | air | 6 in the patent, asphere |
| 8 | infinity | 0.09 | 1.7415 / 14.7 | 7 in the patent |
| 9 | infinity | 0.393225 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.40673 | 1.0782E-02 | 6.9227E-02 | -8.0851E-02 | 8.6626E-02 | -3.069E-02 | 0 |
| 2 | 11.894 | -7.3471E-02 | -2.1443E-01 | 3.8298E-01 | -2.9968E-01 | 0 | 0 |
| 4 | 1.3653 | -2.2484E-01 | 1.8771E-01 | 1.3439E+00 | -1.0263E+01 | 0 | 0 |
| 5 | -1.4125 | -3.296E-02 | -1.9594E-02 | -1.208E-01 | 1.5082E-01 | -7.3808E-02 | 0 |
| 6 | -0.12344 | 7.4959E-02 | -1.9918E-02 | 2.6627E-03 | -1.0508E-04 | 4.0886E-05 | -8.0856E-06 |
| 7 | 50 | -4.2708E-02 | 2.2892E-02 | -6.4265E-03 | 4.4921E-04 | 1.1159E-04 | -1.4562E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.39 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 2.2 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
