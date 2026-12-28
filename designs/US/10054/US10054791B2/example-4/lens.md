# Wide-angle lens, 6 elements, 3.379 mm, f/2.29

- lens: US10054791B2/example-4
- source: US10054791B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.379
- f_number: 2.29
- half_field_deg: 62.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 4 aspheric surfaces. The focal length is 3.379 mm at f/2.29, with a half field of
62.7 degrees.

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
- Half field: 62.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3782 | 1.0201 | 1.77198 / 49.64 | element 1 |
| 2 | 3.4707 | 2.4399 | air |  |
| 3 | -891.9862 | 1.8921 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -10.1687 | 2.262 | air | asphere |
| 5 | infinity | 0.2501 | air | stop |
| 6 | 11.989 | 0.8 | 1.85 / 22.84 | element 3 |
| 7 | 7.7518 | 2.0614 | air |  |
| 8 | 16.61 | 2.063 | 1.8061 / 40.93 | element 4, asphere |
| 9 | -9.3348 | 0.1549 | air | asphere |
| 10 | 7.706 | 3.1235 | 1.70788 / 54.61 | element 5 |
| 11 | -5.8063 | 0.27 | air |  |
| 12 | -4.8699 | 0.8 | 1.95906 / 17.47 | element 6 |
| 13 | -39.2316 | 4.2683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 4.000009 | -2.0050681E-04 | -1.1390021E-04 | 3.7236185E-05 | -2.8017799E-06 | 6.8811735E-09 | 7.1620841E-09 |
| 4 | -0.14980164 | -1.8499323E-04 | 2.7187491E-05 | 7.8688595E-06 | -8.1502255E-07 | -3.6155519E-08 | 4.6971967E-09 |
| 8 | -3.7418395 | 3.0297894E-04 | -1.0507689E-04 | 2.7014417E-07 | 3.9331389E-07 | -4.358542E-07 | -5.5369866E-09 |
| 9 | -1.17492582 | -8.7593446E-05 | -6.1083751E-05 | 6.3442454E-07 | -8.2423003E-07 | -8.3853579E-09 | -2.0161176E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.379 | mm | 0.0135 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
