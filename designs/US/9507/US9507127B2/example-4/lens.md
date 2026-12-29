# Camera lens, 7 elements, 4.91 mm

- lens: US9507127B2/example-4
- source: US9507127B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 1.5
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.91 mm.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5671 | 0.7999 | 1.7725 / 49.6 | element 1 |
| 2 | 3.9995 | 2.2 | air |  |
| 3 | -64.5178 | 2.7 | 1.9229 / 20.9 | element 2, asphere |
| 4 | -9.6381 | 0.2497 | air |  |
| 5 | 30.8617 | 3.55 | 1.618 / 63.3 | element 3 |
| 6 | -7.0917 | 0.2 | air |  |
| 7 | infinity | 0.7496 | air | stop |
| 8 | -10.5844 | 0.8 | 1.9229 / 18.9 | element 4 |
| 9 | 10.8471 | 0.6 | air |  |
| 10 | -82.7195 | 3 | 1.8061 / 40.9 | element 5, asphere |
| 11 | -7.0089 | 0.1072 | air | asphere |
| 12 | 7.6129 | 3.6 | 1.618 / 63.3 | element 6 |
| 13 | -7.6128 | 0.8502 | air |  |
| 14 | -5.4925 | 0.8999 | 1.6034 / 38 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.80562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.3702487E-05 | 7.9431611E-04 | -1.1899369E-03 | 2.1183448E-04 | 4.6400135E-07 | 6.5081839E-05 | -3.555683E-05 |
| 10 | 0 | -1.656006E-03 | 4.7231665E-03 | -4.9882551E-03 | 1.5846179E-03 | 6.2284621E-04 | -4.902867E-04 | 2.0449961E-05 |
| 11 | 0 | 2.1959441E-03 | -2.9599396E-03 | 1.1861529E-03 | 5.2111461E-04 | -5.6640934E-04 | 9.398437E-05 | 4.5098336E-05 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 4.9959536E-06 | 0 |
| 10 | 4.1227663E-05 | -7.6257982E-06 |
| 11 | -1.9218804E-05 | 2.074127E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
