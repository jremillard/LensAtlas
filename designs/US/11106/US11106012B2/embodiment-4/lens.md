# Wide-angle lens, 6 elements, 1.82 mm, f/2.56

- lens: US11106012B2/embodiment-4
- source: US11106012B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.56
- half_field_deg: 70.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
1.82 mm at f/2.56, with a half field of 70.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.511 | 0.926 | 1.544 / 55.9 | element 1, asphere |
| 2 | 16.916 | 0.754 | air | asphere |
| 3 | infinity | 0.35 | 1.7 / 15.5 | element 2, asphere |
| 4 | 19.975 | 0.012 | air | asphere |
| 5 | infinity | 0.038 | air | stop |
| 6 | 2.493 | 0.509 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.373 | -0.01 | air | asphere |
| 8 | infinity | 0.311 | air |  |
| 9 | 2.731 | 0.2 | 1.68 / 18.4 | element 4, asphere |
| 10 | 1.764 | 0.527 | air | asphere |
| 11 | -1.821 | 0.854 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.744 | 0.03 | air | asphere |
| 13 | 1.064 | 0.3 | 1.68 / 18.4 | element 6, asphere |
| 14 | 0.552 | 0.4 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.95074 | 1.2162E-01 | -5.1569E-02 | 2.0826E-02 | -5.9507E-03 | 1.1106E-03 | -1.2033E-04 | 5.715E-06 |
| 2 | -34.437 | 1.8944E-01 | 9.6865E-02 | -4.2892E-01 | 9.0747E-01 | -9.6078E-01 | 5.5727E-01 | -1.2691E-01 |
| 3 | 0 | -8.3513E-02 | -1.1921E-01 | -7.028E-01 | 5.1768E+00 | -2.0263E+01 | 3.8147E+01 | -2.8445E+01 |
| 4 | -47.177 | -1.6676E-02 | -5.282E-01 | 4.1539E+00 | -3.0567E+01 | 1.4091E+02 | -3.5455E+02 | 3.7335E+02 |
| 6 | 11.892 | -4.867E-02 | -2.8318E-01 | -3.2834E-01 | 2.349E+00 | -9.0606E+00 | 1.4826E+01 | -1.6778E+01 |
| 7 | -0.18273 | -1.7201E-02 | -8.1363E-03 | 2.2435E-01 | -2.78E-01 | -3.2187E+00 | 9.601E+00 | -8.884E+00 |
| 9 | -3.4374 | -3.0048E-01 | 1.4205E-01 | -4.2311E-01 | 1.0106E+00 | -1.876E+00 | 1.6249E+00 | -6.6162E-01 |
| 10 | -1.3747 | -2.1804E-01 | 6.0764E-02 | 1.2602E-01 | -2.2973E-01 | 1.5099E-01 | -3.3573E-02 | -1.6414E-03 |
| 11 | 0.47253 | 1.6517E-01 | -2.5376E-01 | 3.0934E-01 | -1.3986E-01 | 8.4487E-03 | 1.3094E-02 | -2.9315E-03 |
| 12 | -1.3464 | 2.9056E-01 | -4.1808E-01 | 2.4492E-01 | 1.094E-02 | -7.2512E-02 | 3.0155E-02 | -4.0107E-03 |
| 13 | -12.582 | -1.1967E-01 | -1.5207E-01 | 1.7853E-01 | -9.1951E-02 | 2.625E-02 | -3.8951E-03 | 2.328E-04 |
| 14 | -4.279 | -1.9157E-01 | 1.0042E-01 | -3.5273E-02 | 6.8245E-03 | -5.7957E-04 | -1.615E-05 | 4.4574E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.26 | mm | 0.0421 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.54 | mm | 0.228 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.99 | mm | 0.0639 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
