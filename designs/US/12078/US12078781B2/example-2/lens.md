# Camera lens, 9 elements, 30.57 mm, f/3.5

- lens: US12078781B2/example-2
- source: US12078781B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.57
- f_number: 3.5
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.57 mm at f/3.5, with a half field of 24.3
degrees.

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
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.9654 | 1.5 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 19.1002 | 3.06 | air | asphere |
| 3 | 16.3865 | 2.73 | 1.95906 / 17.47 | element 2 |
| 4 | -360.9642 | 3 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.6036 | 1.44 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -15.0001 | 0.5 | air | asphere |
| 8 | -39.4021 | 1 | 2.1042 / 17.02 | element 4 |
| 9 | 28.247 | 7.08 | 1.497 / 81.54 | element 5 |
| 10 | -11.6921 | 0.1 | air |  |
| 11 | 6692.7887 | 4.58 | 1.755 / 52.32 | element 6 |
| 12 | -15 | 1.5 | air |  |
| 13 | 32.7072 | 0.7 | 1.95375 / 32.32 | element 7 |
| 14 | 15 | 13.09 | air |  |
| 15 | 113.1282 | 1.11 | 1.90043 / 37.37 | element 8 |
| 16 | 15.1395 | 4.83 | 1.95906 / 17.47 | element 9 |
| 17 | 50.4888 | 21.73 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.017079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0068072E-03 | -3.6616398E-05 | 1.2347323E-06 | -3.483193E-08 | 6.8285102E-10 | -7.7811635E-12 | 3.8105512E-14 |
| 2 | 0 | 9.9896162E-04 | -2.5848697E-05 | 2.2701986E-07 | 1.7965985E-08 | -9.6820811E-10 | 2.0457054E-11 | -1.6440022E-13 |
| 6 | 0 | 2.7982966E-04 | -4.0796298E-06 | 4.969602E-07 | -2.6345976E-08 | 4.5499473E-10 | 6.1790325E-13 | -7.1075673E-14 |
| 7 | 0 | 4.9921244E-04 | -2.3624885E-06 | 4.1496694E-07 | -1.823307E-08 | 2.5057981E-10 | 1.1272709E-12 | -4.0739136E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.57 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
