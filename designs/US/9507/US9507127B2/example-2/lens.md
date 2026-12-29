# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-2
- source: US9507127B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 1.5
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.89 mm.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.9171 | 0.8999 | 1.8348 / 42.7 | element 1 |
| 2 | 3.7817 | 2.0863 | air |  |
| 3 | 402.1602 | 2.7 | 1.6889 / 31.1 | element 2, asphere |
| 4 | -7.3284 | 0.2497 | air |  |
| 5 | 29.8443 | 3.4499 | 1.618 / 63.3 | element 3 |
| 6 | -6.5019 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -8.6828 | 0.7999 | 1.8052 / 25.4 | element 4 |
| 9 | 9.3477 | 0.6 | air |  |
| 10 | -89.1771 | 2.8653 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -6.6544 | 0.1072 | air | asphere |
| 12 | 7.5575 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -7.2865 | 1.0315 | air |  |
| 14 | -5.1335 | 0.8502 | 1.7847 / 26.3 | element 7 |
| 15 | -20 | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 3.07701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.306634E-03 | -2.779659E-03 | 1.1546321E-03 | -5.92389E-04 | 7.4730944E-05 | 1.0249124E-04 | -4.8055549E-05 |
| 10 | 0 | -9.4583077E-05 | 7.1009942E-04 | -4.1812964E-04 | -6.5397848E-04 | 6.1447509E-04 | -1.9617303E-04 | 5.8341263E-06 |
| 11 | 0 | 5.5794377E-03 | -9.5264121E-03 | 6.5158329E-03 | -1.1461634E-03 | -7.1763112E-04 | 2.4245511E-04 | 6.5090033E-05 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 6.3602745E-06 | 0 |
| 10 | 3.9869439E-06 | -1.9528722E-07 |
| 11 | -3.9128704E-05 | 4.799481E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
