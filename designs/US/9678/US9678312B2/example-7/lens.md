# Wide-angle lens, 7 elements, 3.18 mm, f/2.3

- lens: US9678312B2/example-7
- source: US9678312B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.18
- f_number: 2.3
- half_field_deg: 60.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 3.18 mm at f/2.3, with a half field of
60.3 degrees.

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
- Half field: 60.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0927 | 0.8001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.7963 | 3.4313 | air |  |
| 3 | 26.6602 | 1.7765 | 1.95906 / 17.47 | element 2 |
| 4 | -21.4485 | 0.5499 | air |  |
| 5 | 111.3638 | 2.43 | 1.755 / 52.32 | element 3 |
| 6 | -7.6552 | -0.0001 | air |  |
| 7 | infinity | 0.45 | air | stop |
| 8 | -6.4709 | 0.7801 | 1.95906 / 17.47 | element 4 |
| 9 | 34.3187 | 0.4353 | air |  |
| 10 | -133.0608 | 2.5054 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.2152 | 0.1103 | air | asphere |
| 12 | 8.0378 | 4.3211 | 1.618 / 63.33 | element 6 |
| 13 | -7.7129 | 1.716 | air |  |
| 14 | -4.7664 | 1 | 1.95906 / 17.47 | element 7 |
| 15 | -20.1453 | 1.2391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.5626409E-03 | -8.7944243E-03 | 8.7496317E-03 | -6.4157179E-03 | 1.8458404E-03 | -3.1824036E-04 | 3.0943634E-04 |
| 11 | 0 | 7.8634808E-04 | -3.1463332E-03 | 3.0511927E-03 | -1.7517304E-03 | 3.1403495E-04 | 6.0022067E-05 | -2.0163278E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -2.0505868E-04 | 3.8881395E-05 |
| 11 | -6.7082195E-06 | 1.8212528E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.24 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
