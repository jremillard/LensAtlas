# Wide-angle lens, 12 elements, 12.37 mm, f/2.89

- lens: US9835833B2/example-1
- source: US9835833B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 2.89
- half_field_deg: 50.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 12 elements and 3 aspheric surfaces. The focal length is 12.37 mm at f/2.89, with a half
field of 50.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.7143 | 2 | 1.754999 / 52.32 | element 1 |
| 2 | 15.1675 | 9 | air |  |
| 3 | 63.0656 | 2 | 1.517598 / 63.5 | element 2, asphere |
| 4 | 14.3618 | 5.12 | air |  |
| 5 | 28.2767 | 7.76 | 1.804 / 46.58 | element 3 |
| 6 | -15.6249 | 1.5 | 1.595509 / 39.24 | element 4 |
| 7 | 30.009 | 0.2 | air |  |
| 8 | 20.6158 | 1.5 | 1.592824 / 68.63 | element 5 |
| 9 | 10 | 3.42 | air |  |
| 10 | 22.4239 | 5.51 | 1.903658 / 31.32 | element 6 |
| 11 | -10 | 1 | 1.740769 / 27.79 | element 7 |
| 12 | 42.5957 | 1.75 | air |  |
| 13 | infinity | 3.5 | air | stop |
| 14 | 17.9605 | 1.51 | 1.60342 / 38.03 | element 8 |
| 15 | 11.3636 | 7 | 1.496999 / 81.54 | element 9 |
| 16 | -17.0326 | 3.04 | air |  |
| 17 | -8.3333 | 2.04 | 1.8061 / 40.4 | element 10, asphere |
| 18 | -10.3304 | 1.5 | air | asphere |
| 19 | -65.0769 | 1.51 | 1.92286 / 18.9 | element 11 |
| 20 | 167.7408 | 5 | 1.496999 / 81.54 | element 12 |
| 21 | -16.425 | 11.81 | air |  |
| 22 | infinity | 1.22 | 1.516798 / 64.2 |  |
| 23 | infinity | 1.002911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.5397691 | -4.638132E-05 | 3.3758954E-05 | -1.1105315E-05 | 5.0004865E-06 | -1.1781513E-06 | 1.1151818E-07 | 2.5850597E-09 |
| 17 | -1.41108442 | 3.0843868E-04 | 2.3389895E-04 | -1.0977775E-04 | 6.7634935E-05 | -1.6216965E-05 | 1.2554669E-06 | 6.6626637E-07 |
| 18 | -1.16776985 | 3.7793553E-04 | 1.0836979E-04 | 7.1960203E-05 | -3.4384333E-06 | -4.4562234E-06 | 1.5763041E-06 | -5.1157324E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.4537224E-10 | -4.0621889E-11 | 1.0300527E-11 | 5.207632E-13 | -1.2180825E-13 | 8.9573145E-16 | 4.9662513E-16 |
| 17 | -2.951911E-07 | 5.5324227E-08 | -3.5952437E-09 | -7.1462247E-10 | 1.3976078E-10 | 1.6183572E-11 | -7.9557073E-12 |
| 18 | -4.0918396E-08 | 2.2537318E-09 | 8.0047469E-10 | -6.3400336E-11 | -2.6957937E-12 | -1.4910124E-13 | -1.249881E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -9.9403738E-18 | -1.1485039E-18 | 3.8536898E-20 | 1.1545287E-22 |
| 17 | 1.0191129E-12 | -4.9743211E-14 | -2.6958448E-16 | 7.5049473E-17 |
| 18 | 4.2958881E-14 | -2.3692605E-15 | -1.5453271E-16 | 1.2433694E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
