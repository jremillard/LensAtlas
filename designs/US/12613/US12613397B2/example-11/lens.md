# Camera lens, 13 elements, 56.71 mm, f/1.75

- lens: US12613397B2/example-11
- source: US12613397B2
- example: Example 11, TABLE-US-00031 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.71
- f_number: 1.75
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 56.71 mm at f/1.75, with a half field of
25.5 degrees.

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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.9851 | 1.5005 | 1.60562 / 43.88 | element 1 |
| 2 | 45.6368 | 4.6429 | air |  |
| 3 | 56.0251 | 6.0003 | 1.80225 / 45.45 | element 2, asphere |
| 4 | -360.0544 | 8.29 | air | asphere |
| 5 | 56.3702 | 7.4604 | 1.59349 / 67.33 | element 3 |
| 6 | -69.849 | 1.5005 | 1.6727 / 32.17 | element 4 |
| 7 | -214.7762 | 5.2554 | air |  |
| 8 | infinity | 7.1657 | air | stop |
| 9 | -48.4997 | 1.5102 | 1.738 / 32.33 | element 5 |
| 10 | 36.8831 | 3.7567 | 2.00272 / 19.32 | element 6 |
| 11 | 148.6751 | 4.8873 | air |  |
| 12 | -36.0999 | 1.0003 | 1.64769 / 33.84 | element 7 |
| 13 | 121.9219 | 0.3061 | air |  |
| 14 | 98.6177 | 6.2984 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -38.6205 | 1.5 | air | asphere |
| 16 | 79.0409 | 1.2501 | 1.738 / 32.33 | element 9 |
| 17 | 43.0602 | 13.492 | 1.497 / 81.54 | element 10 |
| 18 | -30.3373 | 1.5 | air |  |
| 19 | 52.2076 | 7.7147 | 2.00069 / 25.46 | element 11 |
| 20 | -112.2028 | 1.5202 | 1.7888 / 28.43 | element 12 |
| 21 | 30.0982 | 13.8385 | air |  |
| 22 | -65.8647 | 1.0004 | 1.94595 / 17.98 | element 13 |
| 23 | -138.2921 | 18.8338 | air |  |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.115 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.0246848E-07 | 5.3758084E-10 | -4.8956611E-13 | 7.2466372E-15 | -9.2212175E-18 | -4.321341E-20 | -1.1410614E-22 |
| 4 | 0 | -1.6016483E-07 | -2.8345217E-10 | 5.6586039E-12 | -1.4111265E-14 | -3.034878E-17 | 1.7680421E-19 | -1.6505747E-22 |
| 14 | 0 | -7.369319E-06 | 3.7626865E-09 | 6.8793976E-11 | -4.148789E-13 | 8.3611542E-16 | -1.821768E-19 | -3.2085114E-21 |
| 15 | 0 | 4.9239754E-06 | 4.2591397E-09 | 3.6590867E-11 | -4.711456E-14 | -1.7527013E-16 | 8.1207994E-19 | -4.0699041E-21 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 8.5519999E-25 | -9.8707007E-28 |
| 4 | -2.6511387E-25 | 4.1390939E-28 |
| 14 | 1.0552196E-23 | -3.1898168E-26 |
| 15 | 1.7595802E-23 | -3.9077483E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.71 | mm | 0.227 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.06 | mm | 0.0882 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
