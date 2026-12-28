# Miniature camera lens, 5 elements, 4.201 mm, f/2.41

- lens: US9625681B2/example-2
- source: US9625681B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.201
- f_number: 2.41
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.201 mm at
f/2.41, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.329 | air | stop |
| 2 | 1.34266 | 0.387 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.58169 | 0.088 | air | asphere |
| 4 | -30.61767 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.21569 | 0.529 | air | asphere |
| 6 | -9.09332 | 0.336 | 1.634 / 23.8 | element 3, asphere |
| 7 | -7.45786 | 0.67 | air | asphere |
| 8 | -3.34064 | 0.261 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.98453 | 0.329 | air | asphere |
| 10 | -2.00189 | 0.2 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.28571 | 1.1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.000957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.206327 | 2.1932444E-01 | -6.7907471E-02 | 8.0873815E-03 | 1.7879906E-03 | 1.2116206E-01 | -5.5284165E-02 |
| 3 | -267.03771 | 1.9791771E-02 | 2.5346572E-02 | -3.1585726E-02 | 8.4304957E-02 | -8.3308008E-02 | 1.352432E-02 |
| 4 | 711.18117 | 2.3293449E-03 | 1.0228139E-01 | -1.143416E-03 | -7.3992276E-02 | -1.8389653E-01 | 1.760007E-01 |
| 5 | 5.3341257 | -1.1235581E-01 | 1.5555563E-01 | -8.9059798E-02 | -4.8008765E-02 | -2.3416821E-01 | 1.334857E-01 |
| 6 | 28.169116 | -1.7543339E-01 | -2.413566E-02 | 9.9442135E-02 | 1.1970404E-01 | 5.3907558E-02 | -1.8640081E-01 |
| 7 | 47.343181 | -1.3331537E-01 | -1.9567957E-02 | 7.1112136E-02 | 5.3381122E-02 | 3.2545623E-02 | -2.4581923E-02 |
| 8 | 2.0188898 | -4.4124136E-02 | 3.7862002E-03 | -4.3094909E-02 | 3.1621065E-02 | 4.941459E-04 | -2.1385952E-03 |
| 9 | -3.531233 | -1.611658E-02 | 5.826241E-02 | -2.8014422E-02 | 5.6230378E-03 | -2.4339938E-04 | -3.7834991E-05 |
| 10 | -12.108612 | 6.5497858E-03 | -6.7496945E-03 | 2.0874952E-03 | -1.1854505E-04 | -1.6565242E-05 | 7.9929912E-07 |
| 11 | -30.122046 | -6.1791574E-02 | 1.1808867E-02 | -2.8907327E-03 | 2.7771414E-04 | -7.709402E-06 | 1.2209356E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.201 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.299 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
