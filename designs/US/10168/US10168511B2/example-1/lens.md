# Wide-angle lens, 10 elements, 2.43 mm, f/2.3

- lens: US10168511B2/example-1
- source: US10168511B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.3
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.43 mm at f/2.3, with a half field of
55.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.65187 | 1.014 | 1.755 / 52.32 | element 1 |
| 2 | 3.43523 | 0.901 | air |  |
| 3 | 13.59259 | 0.563 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 3.90267 | 2.608 | air | asphere |
| 5 | -10.54914 | 1.014 | 1.59282 / 68.62 | element 3 |
| 6 | 6.30953 | 0.18 | air |  |
| 7 | 7.23031 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -10.82272 | 2.547 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 7.09771 | 1.112 | 1.59201 / 67.02 | element 5, asphere |
| 11 | -5.44854 | 0.225 | air | asphere |
| 12 | -8.64471 | 0.563 | 1.804 / 46.58 | element 6 |
| 13 | 3.44572 | 2.19 | 1.497 / 81.54 | element 7 |
| 14 | -5.77768 | 0.225 | air |  |
| 15 | 6.1001 | 2.206 | 1.4971 / 81.56 | element 8, asphere |
| 16 | -3.56699 | 0.225 | air | asphere |
| 17 | -5.56614 | 0.563 | 1.804 / 46.58 | element 9 |
| 18 | 5.0302 | 2.235 | 1.497 / 81.54 | element 10 |
| 19 | -6.50113 | 3.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8080107E-18 | 4.3766915E-02 | -1.162642E-02 | -3.4204537E-03 | 1.8948308E-03 | 2.3585042E-04 | -2.0849159E-04 |
| 4 | -6.1420408 | 1.0178207E-03 | 5.6192121E-02 | -5.1427741E-04 | -1.2725928E-02 | 2.4806158E-03 | 2.5270711E-03 | -1.0845483E-03 |
| 10 | 0 | 2.4833926E-17 | -3.5120983E-03 | -3.1293085E-03 | 2.6779953E-03 | -2.925293E-03 | 1.2749621E-03 | 1.0079888E-03 |
| 11 | 0 | 7.0470218E-19 | -4.6725899E-03 | 4.5290302E-03 | -9.5743491E-03 | 4.1638547E-03 | 5.1043092E-03 | -6.6750702E-03 |
| 15 | 0 | -4.7321421E-18 | -3.1642839E-03 | 2.5200367E-03 | -6.0142283E-04 | -1.7534067E-03 | 1.5354013E-03 | -2.9845632E-04 |
| 16 | 0 | 9.4642841E-18 | 4.2630474E-03 | -1.1342408E-03 | 4.415798E-03 | -5.0484162E-03 | 1.9781868E-03 | 3.3416724E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -1.7556099E-06 | 1.2971052E-05 | -1.6260427E-06 |
| 4 | -7.0602398E-05 | 9.6767421E-05 | -1.3417545E-05 |
| 10 | -2.3104476E-03 | 1.4106915E-03 | -3.126994E-04 |
| 11 | 2.2488318E-03 | 7.4830577E-05 | -1.2840299E-04 |
| 15 | -1.5677231E-04 | 8.1179518E-05 | -1.0661407E-05 |
| 16 | -5.3466551E-04 | 1.655437E-04 | -1.7438084E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
