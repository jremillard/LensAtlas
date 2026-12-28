# Miniature camera lens, 4 elements, 5.72 mm, f/2.88

- lens: US7688523B2/example-4
- source: US7688523B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens". It has 4
elements and 8 aspheric surfaces. The focal length is 5.72 mm at f/2.88.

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
| 2 | 3.259 | 1.24 | 1.5891 / 61.2 | element 1, asphere |
| 3 | -3.074 | 0.1 | air | asphere |
| 4 | -19.01 | 0.53 | 1.6889 / 31.2 | element 2, asphere |
| 5 | 2.617 | 1.02 | air | asphere |
| 6 | 3.884 | 0.71 | 1.583 / 30 | element 3, asphere |
| 7 | 3.188 | 0.57 | air | asphere |
| 8 | 1.727 | 1.01 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.732 | 0.8 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.644651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.0806011 | -1.697E-02 | -3.48063E-03 | -4.53912E-03 | 0 | 0 |
| 3 | -7.14429 | -2.9326E-02 | 7.92943E-03 | -6.31331E-03 | 0 | 0 |
| 4 | 30 | -1.54198E-02 | 3.42826E-02 | -1.38547E-02 | 1.51018E-03 | 0 |
| 5 | 1.00857 | -4.3061E-02 | 3.62011E-02 | -1.63055E-02 | 5.4147E-03 | -1.19333E-03 |
| 6 | -7.90859 | -3.39286E-03 | 1.68555E-03 | -8.31128E-04 | 8.462E-05 | 7.23E-07 |
| 7 | -30 | -5.46682E-03 | 2.08947E-03 | -5.90693E-04 | 3.8069E-05 | 7.1E-07 |
| 8 | -5.66586 | -4.06529E-02 | 3.27737E-03 | 4.554E-06 | -6.84E-06 | 1E-08 |
| 9 | -5.27519 | -2.74649E-02 | 2.73935E-03 | -2.53683E-04 | 1.3941E-05 | -2.9E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
