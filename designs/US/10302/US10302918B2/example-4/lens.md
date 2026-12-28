# Wide-angle lens, 6 elements, 0.93 mm, f/2

- lens: US10302918B2/example-4
- source: US10302918B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.93
- f_number: 2
- half_field_deg: 106
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has 6
elements and 10 aspheric surfaces. The focal length is 0.93 mm at f/2, with a half field of 106
degrees.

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
- Half field: 106 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.915 | 1.3 | 1.58913 / 61.25 | element 1 |
| 2 | 3.497 | 2.173 | air |  |
| 3 | 7.875 | 0.55 | 1.54442 / 56 | element 2, asphere |
| 4 | 0.89 | 1.254 | air | asphere |
| 5 | 3.326 | 1.306 | 1.64 / 23.5 | element 3, asphere |
| 6 | -66.597 | 0.09 | air | asphere |
| 7 | infinity | 0.72 | air | stop |
| 8 | 2.961 | 1.402 | 1.54442 / 56 | element 4, asphere |
| 9 | -1.545 | 0.04 | air | asphere |
| 10 | -1.804 | 0.45 | 1.64 / 23.5 | element 5, asphere |
| 11 | 7.338 | 0.05 | air | asphere |
| 12 | 2.766 | 1.905 | 1.59201 / 67.02 | element 6, asphere |
| 13 | -2.08 | 0.12 | air | asphere |
| 14 | infinity | 1 | 1.517 / 64.2 |  |
| 15 | infinity | 1.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 6.862 | 8.2714E-03 | -6.5087E-03 | 8.7721E-04 | -4.7806E-05 | 0 | 0 |
| 4 | -3.4583 | 5.0731E-01 | -3.6609E-01 | 3.0893E-01 | -1.0788E-01 | 0 | 0 |
| 5 | 2.1483 | 3.2784E-02 | 5.8456E-02 | -7.1617E-02 | 6.145E-02 | -1.8807E-02 | -2.7135E-03 |
| 6 | -15 | 5.0127E-02 | -9.6213E-02 | 5.8326E-01 | -1.2699E+00 | 1.2755E+00 | -5.0689E-01 |
| 8 | 1.0073 | 1.2513E-02 | -5.249E-02 | 6.7777E-02 | -5.4449E-02 | 2.3411E-02 | -4.1237E-03 |
| 9 | -0.32127 | -6.2004E-02 | 7.7325E-02 | -3.5078E-02 | 6.349E-03 | 5.1933E-04 | 0 |
| 10 | -0.03989 | -5.732E-02 | 8.966E-02 | -4.1341E-02 | 2.6675E-03 | 1.0593E-03 | 5.6973E-04 |
| 11 | 5.1259 | 1.6899E-02 | 1.0337E-02 | -7.1811E-03 | 1.0443E-03 | 0 | 0 |
| 12 | -0.26481 | -2.0248E-02 | -8.121E-04 | 1.0733E-03 | -1.1344E-04 | 0 | 0 |
| 13 | -5.3977 | -3.955E-02 | 1.4579E-02 | -4.2134E-03 | 6.1635E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
