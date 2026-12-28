# Miniature camera lens, 5 elements, 3.91 mm, f/2.4

- lens: US9329363B2/example-2
- source: US9329363B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.91 mm at f/2.4, with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.093 | air | stop |
| 2 | 1.96884 | 0.797 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.96396 | 0.1 | air | asphere |
| 4 | -7.11245 | 0.277 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.27421 | 0.485 | air | asphere |
| 6 | -1.47205 | 0.484 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -1.05921 | 0.12 | air | asphere |
| 8 | -31.88305 | 0.451 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -34.40265 | 0.189 | air | asphere |
| 10 | 8.19298 | 0.55 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.50599 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.6712958 | -3.7513323E-03 | 8.4844111E-01 | -2.8125622E+00 | 4.1148239E+00 | -3.0121711E+00 | 7.6012449E-01 |
| 3 | 6.7157007 | -4.0587886E-02 | 3.2706332E-01 | -2.1846583E+00 | 4.3950719E+00 | -3.807873E+00 | 1.2360043E+00 |
| 4 | -21.00001 | 7.0019256E-02 | 6.4900708E-02 | -1.3375906E+00 | 2.4423895E+00 | -1.5751326E+00 | 3.7475556E-01 |
| 5 | -20.293003 | 2.3115359E-01 | -3.4128346E-01 | 5.2834327E-01 | -8.2664853E-01 | 7.7265265E-01 | -2.229634E-01 |
| 6 | -2.644103 | -4.875824E-02 | 3.0206569E-02 | 4.2102326E-01 | -5.927449E-01 | 3.3415534E-01 | -8.486571E-02 |
| 7 | -4.5123557 | -2.8374065E-01 | 3.0172653E-01 | 1.0445162E-01 | -3.7234085E-01 | 4.1661536E-01 | -1.6770483E-01 |
| 8 | 10.403136 | 1.7370397E-01 | -3.6937147E-01 | 4.7458518E-01 | -3.9540754E-01 | 1.7608646E-01 | -3.1048937E-02 |
| 9 | 19.000009 | 1.9935414E-02 | -1.7921755E-01 | 3.7382926E-01 | -3.3708811E-01 | 1.3783948E-01 | -2.1003455E-02 |
| 10 | 7.427053 | -1.8360411E-01 | -1.1654024E-01 | 4.3062275E-01 | -3.3618841E-01 | 1.1375091E-01 | -1.4640247E-02 |
| 11 | -5.8541044 | -2.1255394E-01 | 2.144805E-01 | -9.9967184E-02 | 2.3749326E-02 | -2.2650669E-03 | -5.952376E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.178 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
