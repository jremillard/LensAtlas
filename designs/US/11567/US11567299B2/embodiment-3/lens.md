# Wide-angle lens, 7 elements, 6.158 mm, f/1.4

- lens: US11567299B2/embodiment-3
- source: US11567299B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.158
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical image capturing system". It has 7 elements and 12
aspheric surfaces. The focal length is 6.158 mm at f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.468 | air | stop |
| 2 | 5.4014152 | 0.493 | 2.001 / 29.13 | element 1 |
| 3 | 14.13623705 | 0.05 | air |  |
| 4 | 11.65854746 | 0.2 | 1.661 / 20.4 | element 2, asphere |
| 5 | 5.499580028 | 0.794 | air | asphere |
| 6 | -84.78586346 | 0.833 | 1.565 / 58 | element 3, asphere |
| 7 | -9.446244016 | 0.05 | air | asphere |
| 8 | 10.1705759 | 0.293 | 1.661 / 20.4 | element 4, asphere |
| 9 | 8.299728444 | 0.335 | air | asphere |
| 10 | -23.89336668 | 1.397 | 1.565 / 54.5 | element 5, asphere |
| 11 | -18.86523306 | 0.998 | air | asphere |
| 12 | -8.597997285 | 1.567 | 1.565 / 58 | element 6, asphere |
| 13 | -2.306859354 | 0.05 | air | asphere |
| 14 | 4.262214926 | 1.343 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.816246036 | 1.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.799209 | -4.884782E-04 | -4.82584E-04 | 1.359708E-04 | -1.551034E-05 |
| 5 | 1.294944 | -1.533054E-03 | -6.351386E-04 | 1.236536E-04 | -1.888967E-05 |
| 6 | 32.76487 | -1.747309E-03 | -1.033894E-03 | 1.303549E-04 | -3.838865E-05 |
| 7 | -3.144359 | -9.580182E-03 | -1.078936E-04 | -1.977229E-05 | -1.232249E-05 |
| 8 | 12.69966 | -1.523385E-02 | -4.207936E-04 | -1.265021E-04 | 5.999883E-06 |
| 9 | -4.759874 | -7.183073E-03 | -4.915479E-04 | 3.522344E-05 | 3.043159E-06 |
| 10 | 50 | -5.634744E-03 | 2.803615E-04 | 5.018122E-05 | -2.265976E-06 |
| 11 | 25.36329 | -3.499732E-03 | 4.190059E-05 | -3.938402E-05 | 2.050014E-06 |
| 12 | -2.381337 | 2.234887E-03 | -6.143953E-05 | -1.630222E-05 | 5.750782E-07 |
| 13 | -2.568091 | -8.913811E-04 | -2.202309E-05 | 1.301054E-05 | -4.448378E-07 |
| 14 | -15.70552 | -9.767228E-04 | -3.11381E-04 | 1.832144E-05 | -3.421652E-07 |
| 15 | -4.442539 | -2.465185E-03 | 6.284646E-05 | -1.043603E-06 | 2.025937E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1581 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.818 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.681 | mm | 0.149 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -72.195 | mm | 0.578 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 143.696 | mm | 1.15 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.103 | mm | 0.0408 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.083 | mm | 0.0487 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  Abbe numbers.
- **Doubtful value** `f_element2` (calculated -15.9556): printed -15.818 vs -15.956 from the data;
  matches n about 1.667 instead of the printed 1.661.
- **Doubtful value** `f_element4` (calculated -72.7976): printed -72.195 vs -72.798 from the data;
  matches n about 1.667 instead of the printed 1.661.
