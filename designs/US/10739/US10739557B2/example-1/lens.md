# Camera lens, 9 elements, 18.501 mm, f/2.89

- lens: US10739557B2/example-1
- source: US10739557B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.501
- f_number: 2.89
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 18.501 mm at f/2.89, with a half field of 37.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.49536 | 1.196 | 1.48749 / 70.24 | element 1 |
| 2 | 7.47068 | 9.592 | air |  |
| 3 | 132.64967 | 3.267 | 1.883 / 40.76 | element 2 |
| 4 | -8.7426 | 0.896 | 1.6668 / 33.05 | element 3 |
| 5 | -83.60663 | 1.194 | air |  |
| 6 | infinity | 1.4 | air | stop |
| 7 | 11.7414 | 2.9 | 1.7725 / 49.6 | element 4 |
| 8 | 6.96123 | 3.436 | 1.497 / 81.61 | element 5 |
| 9 | -100.32361 | 0.499 | air |  |
| 10 | -18.66232 | 2.286 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -11.28556 | 2.393 | air | asphere |
| 12 | -6.24991 | 1.548 | 1.8061 / 40.73 | element 7, asphere |
| 13 | -10.50784 | 3.158 | air | asphere |
| 14 | -1495.57928 | 0.999 | 1.89286 / 20.36 | element 8 |
| 15 | 72.79315 | 4.97 | 1.48749 / 70.24 | element 9 |
| 16 | -16.80658 | 10 | air |  |
| 17 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 18 | infinity | 2.593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 4.7673684E-04 | -1.4458765E-04 | 2.3455783E-04 | -7.9871867E-05 | -5.7626974E-05 | 1.3977004E-04 | -1.530404E-04 |
| 11 | -1 | 1.2073552E-04 | 4.9325509E-04 | -2.7510162E-04 | 2.5263317E-04 | -2.5731689E-04 | 2.6151934E-04 | -2.2753489E-04 |
| 12 | -1 | 1.5344417E-03 | 5.6463E-04 | 4.4267606E-04 | 2.254978E-04 | -5.3003708E-04 | 5.2119294E-04 | -4.0305249E-04 |
| 13 | -1 | 1.9418523E-03 | -4.6478728E-04 | 9.2661157E-04 | -9.1963541E-05 | -2.4289451E-04 | 2.5310387E-04 | -1.7874464E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 1.1221689E-04 | -6.1421251E-05 | 2.646835E-05 | -9.073564E-06 | 2.4374771E-06 | -5.0218636E-07 | 7.7599056E-08 |
| 11 | 1.5501455E-04 | -8.1558324E-05 | 3.3358109E-05 | -1.0655138E-05 | 2.6505243E-06 | -5.0790474E-07 | 7.3458215E-08 |
| 12 | 2.5356067E-04 | -1.2569026E-04 | 4.8485442E-05 | -1.4562763E-05 | 3.4021844E-06 | -6.1250365E-07 | 8.3271176E-08 |
| 13 | 1.0173268E-04 | -4.6118613E-05 | 1.6375258E-05 | -4.5341765E-06 | 9.7588818E-07 | -1.616998E-07 | 2.0224158E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -8.7312695E-09 | 6.788696E-10 | -3.2721529E-11 | 7.3673275E-13 |
| 11 | -7.7486566E-09 | 5.6208317E-10 | -2.5050335E-11 | 5.1677388E-13 |
| 12 | -8.2567388E-09 | 5.6280803E-10 | -2.3564987E-11 | 4.5686362E-13 |
| 13 | -1.8453215E-09 | 1.1582217E-10 | -4.4683001E-12 | 7.9845279E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.501 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.439 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
