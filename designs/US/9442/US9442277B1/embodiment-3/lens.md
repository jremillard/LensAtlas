# Wide-angle lens, 7 elements, 2.603 mm, f/2.8

- lens: US9442277B1/embodiment-3
- source: US9442277B1
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.603
- f_number: 2.8
- half_field_deg: 74.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AO Ether Optronics (Shenzhen) Limited from the patent "Wide-angle lens". It has
7 elements and 6 aspheric surfaces. The focal length is 2.603 mm at f/2.8, with a half field of
74.75 degrees.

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
- Half field: 74.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.802 | 0.728 | 1.957 / 13.8 | element 1 |
| 2 | 4.912 | 1.533 | air |  |
| 3 | 5.221 | 0.743 | 1.695 / 49.1 | element 2, asphere |
| 4 | 2.238 | 2.852 | air | asphere |
| 5 | -65.14 | 2.8 | 1.877 / 17.4 | element 3, asphere |
| 6 | -6.669 | 2.893 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 13.11 | 1 | 1.758 / 29.3 | element 4 |
| 9 | -9.128 | 1.311 | air |  |
| 10 | -18.048 | 0.7 | 1.873 / 15 | element 5 |
| 11 | 3.65 | 2.397 | 1.625 / 59.3 | element 6 |
| 12 | -9.113 | 0.1 | air |  |
| 13 | 6.694 | 2.759 | 1.487 / 70.4 | element 7, asphere |
| 14 | -65.342 | 1.527 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 1.076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.6091 | -1.471E-03 | -1.55E-04 | 4.564E-06 | -1.5234E-08 | 1.5888E-09 | 0 | 0 |
| 4 | -0.71276 | -8.7625E-04 | -4.4837E-04 | -6.1467E-06 | -2.1757E-06 | 1.6854E-07 | 0 | 0 |
| 5 | 109.92 | -9.5594E-04 | -8.1392E-06 | -8.9345E-06 | -3.0498E-07 | 2.1511E-09 | 0 | 0 |
| 6 | -0.6374 | -2.6332E-04 | -5.6309E-05 | 6.462E-07 | -5.084E-08 | 1.4625E-10 | 0 | 0 |
| 13 | -2.3443 | 1.1968E-04 | -4.0779E-05 | -2.7012E-06 | 2.6345E-07 | 4.7623E-09 | 1.021E-10 | -1.8913E-12 |
| 14 | 5.0867 | 1.2028E-03 | -1.1506E-04 | -6.4554E-06 | 4.4044E-07 | -4.885E-11 | 4.8662E-11 | 8.4777E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.603 | mm | 0.0104 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
