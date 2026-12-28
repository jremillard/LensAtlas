# Camera lens, 6 elements, 6.49 mm, f/1.7

- lens: US10816759B2/example-4
- source: US10816759B2
- example: Example 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 1.7
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
optical apparatus". It has 6 elements and 5 aspheric surfaces. The focal length is 6.49 mm at f/1.7,
with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7901 | 1.0001 | 1.651 / 56.24 | element 1 |
| 2 | 4.7612 | 2.1449 | air |  |
| 3 | -35.5377 | 3.8675 | 1.80625 / 40.91 | element 2, asphere |
| 4 | -8.3501 | 0.2 | air | asphere |
| 5 | infinity | 1.9688 | air | stop |
| 6 | -19.3711 | 1.1 | 1.92286 / 18.9 | element 3 |
| 7 | 80.5171 | 0.2001 | air |  |
| 8 | -93.4276 | 2.7476 | 1.755 / 52.32 | element 4 |
| 9 | -8.6961 | 0.2136 | air |  |
| 10 | 7.4861 | 3.4876 | 1.6993 / 51.11 | element 5, asphere |
| 11 | -43.0083 | 1 | air | asphere |
| 12 | -12.5249 | 1.0001 | 1.90682 / 21.17 | element 6, asphere |
| 13 | 184.5917 | 0.3 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.65 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 3.5223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | -10.83224 | -1.4777353E-03 | -1.2658246E-04 | 2.3599678E-05 | -8.9051993E-06 | -7.6271113E-07 | 1.8142933E-08 | 6.7912799E-09 |
| 4 | -8.4617116 | -2.1156093E-03 | -1.1039353E-04 | 1.1268072E-04 | -6.4034224E-06 | -2.7950447E-06 | 1.9333518E-07 | 2.9289308E-08 |
| 10 | -0.46666247 | 5.0960892E-04 | -3.4819925E-05 | 2.29058E-05 | 6.6641966E-06 | -1.1846613E-06 | -5.0135148E-08 | 2.0820502E-08 |
| 11 | 2.9815937 | -8.4889939E-04 | 1.8051915E-04 | -4.3570358E-05 | -2.2118771E-05 | 1.6768231E-05 | -6.0094406E-07 | -6.5083104E-07 |
| 12 | 8.9999923 | -1.5080767E-03 | -5.9796704E-05 | 4.6374258E-05 | 1.0736519E-05 | -4.9200041E-06 | -8.2700168E-07 | 1.1856753E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.49 | mm | 0.026 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
