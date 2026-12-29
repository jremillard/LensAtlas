# Miniature camera lens, 4 elements, 4.68 mm, f/2.88

- lens: US7474478B2/example-9
- source: US7474478B2
- example: Example 9, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.68
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.68 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.77 | 1.14 | 1.59201 / 67 | element 1, asphere |
| 2 | -5.14 | 0.1 | air | asphere |
| 3 | 13.09 | 0.56 | 1.63219 / 23.4 | element 2, asphere |
| 4 | 2 | 0.66 | air | asphere |
| 5 | -19.24 | 1.25 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.5 | 0.1 | air | asphere |
| 7 | 5.05 | 0.76 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.24 | 0.53 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.740258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.135559 | -9.21985E-03 | 7.15308E-03 | -1.47414E-02 | 5.88636E-03 | 0 |
| 2 | -4.42529 | 6.05381E-04 | -7.46532E-03 | 6.78094E-03 | -5.14924E-03 | 0 |
| 3 | -19.0054 | -3.93194E-02 | 8.67095E-03 | 1.53699E-02 | -9.49086E-03 | 0 |
| 4 | -1.47471 | -2.66788E-02 | 1.13485E-02 | 3.82194E-03 | -3.53742E-04 | -6.91958E-04 |
| 5 | -7.44333 | 4.67771E-02 | -2.54744E-02 | 8.50262E-03 | -1.05785E-03 | 2.32431E-05 |
| 6 | -5.01149 | -2.22566E-02 | 1.12925E-02 | -3.158E-03 | 1.29641E-03 | -1.72768E-04 |
| 7 | -0.386979 | -8.87656E-02 | 1.78098E-02 | -7.94876E-04 | -1.01536E-04 | 7.47826E-06 |
| 8 | -5.53854 | -5.54412E-02 | 1.15708E-02 | -1.96871E-03 | 1.99122E-04 | -9.10669E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.74 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
