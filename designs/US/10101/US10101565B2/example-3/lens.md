# Camera lens, 7 elements, 19.146 mm, f/2

- lens: US10101565B2/example-3
- source: US10101565B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.146
- f_number: 2
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 19.146 mm at f/2, with a half field of 36.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.17427 | 0.46 | 1.5927 / 35.31 | element 1 |
| 2 | 6.80509 | 2.219 | 1.883 / 40.76 | element 2 |
| 3 | 32.7984 | 1.188 | air |  |
| 4 | infinity | 1.425 | air | stop |
| 5 | -19.11103 | 0.555 | 1.69895 / 30.13 | element 3 |
| 6 | 8.50562 | 3.15 | 1.883 / 40.76 | element 4 |
| 7 | -17.3692 | 1.15 | air |  |
| 8 | -6.54879 | 1.542 | 1.56867 / 58.5 | element 5, asphere |
| 9 | -9.44298 | 4.497 | air | asphere |
| 10 | 80.82271 | 1.5 | 1.68201 / 31.43 | element 6, asphere |
| 11 | 34.16046 | 0.281 | air | asphere |
| 12 | 32.80578 | 4.32 | 1.883 / 40.76 | element 7 |
| 13 | 77.88003 | 3 | air |  |
| 14 | infinity | 1.3 | 1.49784 / 54.98 |  |
| 15 | infinity | 1.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 1.3782299E-03 | -3.6997291E-03 | 3.3681619E-03 | -7.5986859E-04 | -5.3532224E-04 | 4.3160944E-04 | -1.0650521E-04 |
| 9 | -1 | 1.6676754E-03 | -1.8335552E-03 | 1.174885E-03 | -1.2035532E-05 | -1.8794551E-04 | 5.178932E-05 | 7.2448503E-06 |
| 10 | -1 | 7.1558711E-03 | -4.8021486E-03 | 7.1422544E-04 | 1.6874481E-04 | -6.9018764E-05 | 8.1274057E-07 | 2.4123158E-06 |
| 11 | -1 | 5.5995896E-03 | -2.8094446E-03 | 1.4207462E-04 | 1.3115271E-04 | -2.6803727E-05 | -1.3953091E-06 | 8.5543702E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -2.6087214E-05 | 3.1009563E-05 | -7.7830763E-06 | -1.7600284E-06 | 1.2281032E-06 | -9.1421069E-08 | -6.0783155E-08 |
| 9 | -5.7510225E-06 | 6.1824664E-07 | 2.443337E-07 | -7.3809381E-08 | -1.4270243E-09 | 2.9376492E-09 | -1.9038881E-10 |
| 10 | -1.9081862E-07 | -4.5534305E-08 | 5.3486267E-09 | 5.5415356E-10 | -8.1215531E-11 | -4.5610356E-12 | 7.6746496E-13 |
| 11 | -3.0913949E-08 | -1.2229615E-08 | 9.4454276E-10 | 8.3877411E-11 | -9.9256894E-12 | -1.6272599E-13 | 4.397461E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 1.2422757E-08 | 5.0752964E-10 | -3.2668466E-10 | 2.3708789E-11 |
| 9 | -5.5421623E-11 | 5.8875105E-12 | 3.962256E-13 | -5.2236758E-14 |
| 10 | 2.2461072E-14 | -4.1642606E-15 | -4.9134821E-17 | 9.82285E-18 |
| 11 | -6.9589357E-16 | -6.3239958E-17 | 3.2487669E-18 | -8.5354671E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.146 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.027 | mm | 0.0201 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
