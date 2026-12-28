# Camera lens, 7 elements, 7.962 mm, f/1.6117

- lens: US12724244B2/table-29
- source: US12724244B2
- example: Table 29, TABLE-US-00029 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.962
- f_number: 1.6117
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 2 aspheric surfaces. The focal length is 7.962 mm at
f/1.61, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8156 | 1.5 | 1.57 / 56.13 | element 1 |
| 2 | 6.2517 | 3.956 | air |  |
| 3 | -10.4538 | 1 | 1.66 / 35.48 | element 2 |
| 4 | 16.1095 | 1.4282 | air |  |
| 5 | 48.1804 | 4.574 | 1.57 / 71.3 | element 3 |
| 6 | -12.6206 | 0.0999 | air |  |
| 7 | 16.0907 | 2.9736 | 1.91 / 35.25 | element 4 |
| 8 | -218.8028 | 5.1905 | air |  |
| 9 | infinity | 0.6543 | air | stop in the patent, stop |
| 10 | 12.0942 | 2.0197 | 1.95 / 17.94 | element 5 |
| 11 | 5.482 | 4.355 | 1.7 / 51.12 | element 6 |
| 12 | -31.7917 | 2.4689 | air |  |
| 13 | 42.1062 | 3.0003 | 1.59 / 61.31 | element 7, asphere |
| 14 | 19.8152 | 1.0347 | air | asphere |
| 15 | infinity | 0.5 | 1.52 / 64.2 |  |
| 16 | infinity | 1.6 | air |  |
| 17 | infinity | 0.5 | 1.52 / 64.2 |  |
| 18 | infinity | 0.1294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 13 | 12.7937 | -1.3754E-03 | -2.0363E-05 | 6.9953E-06 | -9.1071E-07 | 5.9951E-08 | -2.1341E-09 | 4.7852E-11 |
| 14 | -9.5517 | -1.4524E-03 | -9.0469E-06 | 2.2139E-06 | -1.6022E-07 | -6.4973E-10 | 5.1006E-10 | -1.8092E-11 |

| surface | A18 | A20 |
|---|---|---|
| 13 | -1.23294E-12 | 2.39836E-14 |
| 14 | 6.49965E-14 | 3.79325E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9616 | mm | 0.0318 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length.
