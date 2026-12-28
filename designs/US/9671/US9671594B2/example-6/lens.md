# Camera lens, 9 elements, 38.656 mm, f/2.16

- lens: US9671594B2/example-6
- source: US9671594B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.656
- f_number: 2.16
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 38.656 mm at f/2.16, with a half field of 21.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.99961 | 2.55 | 1.883 / 40.76 | element 1 |
| 2 | 152.86689 | 0.125 | air |  |
| 3 | 31.02574 | 4.01 | 1.755 / 52.32 | element 2 |
| 4 | -382.78662 | 1 | 1.89286 / 20.36 | element 3 |
| 5 | 96.61837 | 2.871 | air |  |
| 6 | 123.5521 | 0.825 | 1.72916 / 54.68 | element 4 |
| 7 | 27.77747 | 10.386 | air |  |
| 8 | infinity | 4.093 | air | stop |
| 9 | -61.67046 | 2.649 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -26.67331 | 0.2 | air | asphere |
| 11 | -24.96065 | 4.51 | 1.7725 / 49.6 | element 6 |
| 12 | -10.33061 | 1.06 | 1.60342 / 38.03 | element 7 |
| 13 | 19.99604 | 7.75 | 1.7725 / 49.6 | element 8 |
| 14 | -19.99666 | 5.52 | air |  |
| 15 | -15.86251 | 1.325 | 1.51633 / 64.06 | element 9, asphere |
| 16 | -249.99776 | 8.05 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | 1.365644E-18 | -9.2232401E-05 | 4.6578346E-05 | -7.6095991E-05 | 5.5205671E-05 | -1.8720673E-05 | 1.0342205E-06 |
| 10 | -0.54007933 | 3.7072311E-18 | 6.5185197E-06 | 6.270174E-05 | -1.372697E-04 | 1.0203442E-04 | -3.4462121E-05 | 3.3297995E-06 |
| 15 | -2.6703883 | 0 | 6.5783777E-04 | -5.9410516E-04 | 9.3761464E-05 | 2.5190967E-05 | -8.7675988E-06 | -8.7610764E-09 |
| 16 | 9.635854 | -3.805389E-18 | 1.2321625E-03 | -1.0047033E-03 | 2.433656E-04 | -1.7764982E-06 | -8.586564E-06 | 1.0216975E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 1.196284E-06 | -3.0563353E-07 | -4.9570785E-09 | 1.1213267E-08 | -1.0640885E-09 | -1.3044394E-10 | 2.5931141E-11 |
| 10 | 1.1485396E-06 | -3.2291578E-07 | 9.852565E-10 | 8.2491549E-09 | -6.0556289E-10 | -9.7020405E-11 | 1.1454255E-11 |
| 15 | 2.8316235E-07 | -2.2396999E-08 | -4.2941833E-09 | 6.1764997E-10 | 2.6044895E-11 | -7.615704E-12 | 6.8849306E-14 |
| 16 | 9.6173168E-08 | -2.4354091E-08 | 7.2589069E-11 | 2.6554252E-10 | -1.1225679E-11 | -1.4690814E-12 | 1.0208724E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -2.9706453E-13 | -1.7462708E-13 | 1.0209571E-14 | -7.924507E-17 |
| 10 | 5.2166457E-13 | -8.8520926E-14 | -9.005237E-16 | 2.5285279E-16 |
| 15 | 4.5873075E-14 | -1.6077058E-15 | -1.0946814E-16 | 5.5497167E-18 |
| 16 | 3.502003E-15 | -3.6092739E-16 | -1.282766E-18 | 3.8725216E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.656 | mm | 0.155 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
