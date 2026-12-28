# Camera lens, 11 elements, 23.75 mm, f/1.45

- lens: US9329362B2/example-2
- source: US9329362B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.75
- f_number: 1.45
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 23.75 mm at f/1.45, with a half field of
30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.029 | 1.5 | 1.92286 / 20.9 | element 1 |
| 2 | 23.458 | 15.56 | air |  |
| 3 | 45.564 | 3.37 | 1.883 / 40.8 | element 2 |
| 4 | -141.923 | 0.3 | air |  |
| 5 | 21.932 | 4.03 | 1.883 / 40.8 | element 3 |
| 6 | 175.645 | 1.21 | 1.48749 / 70.2 | element 4 |
| 7 | 16.192 | 2.16 | air |  |
| 8 | 38.858 | 1.4 | 1.58313 / 59.5 | element 5, asphere |
| 9 | 23.893 | 3.47 | air | asphere |
| 10 | infinity | 7 | air | stop |
| 11 | -9.25 | 1.3 | 1.8061 / 40.7 | element 6, asphere |
| 12 | -12.253 | 0.15 | air | asphere |
| 13 | 166.979 | 5.32 | 1.883 / 40.8 | element 7 |
| 14 | -13.25 | 1.22 | 1.8081 / 22.8 | element 8 |
| 15 | 96.901 | 5.03 | 1.883 / 40.8 | element 9 |
| 16 | -22.459 | 1 | air |  |
| 17 | 154.164 | 3.93 | 1.497 / 81.6 | element 10 |
| 18 | -31.532 | 1.21 | 1.59551 / 39.2 | element 11 |
| 19 | 83.4 | 10 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 3.080252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 4.4789414E-05 | -5.6156146E-05 | -4.1295918E-05 | 2.3891806E-05 | -2.851189E-06 | -1.7014671E-06 | 6.6869374E-07 |
| 9 | -1 | -1.8199505E-04 | 1.3361861E-04 | -1.6333324E-04 | 7.8991714E-05 | -1.9064514E-05 | 3.2932208E-07 | 1.0272231E-06 |
| 11 | -1 | 3.852416E-04 | -4.1965585E-05 | 6.5727835E-05 | 5.5630509E-05 | -3.128801E-05 | 8.8527376E-07 | 3.2480529E-06 |
| 12 | -1 | 5.3950742E-04 | -8.1929323E-05 | 7.3385394E-05 | 6.3273868E-05 | -4.2574766E-05 | 8.8416035E-06 | 6.0808674E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -4.8321472E-08 | -1.7371737E-08 | 3.5282654E-09 | 1.664838E-11 | -6.0182072E-11 | 4.044637E-12 | 3.4307479E-13 |
| 9 | -2.0794882E-07 | -5.6838309E-09 | 6.4357877E-09 | -4.7842118E-10 | -7.5146024E-11 | 1.1344431E-11 | 1.7442979E-13 |
| 11 | -7.9361355E-07 | -3.7619234E-08 | 3.7574953E-08 | -3.168064E-09 | -5.8209765E-10 | 1.0219798E-10 | 1.2220569E-12 |
| 12 | -5.930972E-07 | 8.0755737E-08 | 6.3776947E-09 | -2.8247127E-09 | 1.9898867E-10 | 2.3822254E-11 | -4.6532719E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | -4.6689975E-14 | 2.144287E-16 | 1.6074487E-16 | -5.737438E-18 |
| 9 | -9.6683719E-14 | 2.6096248E-15 | 2.9995755E-16 | -1.4521623E-17 |
| 11 | -1.0871487E-12 | 3.9646013E-14 | 3.7878125E-15 | -2.2357412E-16 |
| 12 | 1.5913901E-13 | 2.1175841E-14 | -2.1899726E-15 | 6.2161425E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.75 | mm | 0.095 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.93 | mm | 0.0597 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
