# Wide-angle lens, 7 elements, 2.658 mm, f/1.6

- lens: US9897781B2/embodiment-5
- source: US9897781B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.658
- f_number: 1.6
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 2.658 mm at
f/1.6, with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.44093391 | 2.059 | 1.497 / 81.61 | element 1 |
| 2 | 9.864218248 | 5.534 | air |  |
| 3 | 82.95493693 | 2.025 | 1.565 / 58 | element 2, asphere |
| 4 | 4.473865046 | 4.767 | air | asphere |
| 5 | 13.06873949 | 18.316 | 1.514 / 56.8 | element 3, asphere |
| 6 | -8.749115477 | 0.02 | air | asphere |
| 7 | infinity | 0.261 | air | stop |
| 8 | 5.444472206 | 3.686 | 1.565 / 58 | element 4, asphere |
| 9 | -8.593935657 | 0.431 | air | asphere |
| 10 | -11.87053122 | 0.704 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.924147368 | 0.458 | air | asphere |
| 12 | 6.367907046 | 2.067 | 1.565 / 58 | element 6, asphere |
| 13 | 39.95876781 | 1.772 | air | asphere |
| 14 | 23.66118522 | 1.527 | 1.565 / 58 | element 7, asphere |
| 15 | -9.312791095 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 28.10825 | -6.799335E-06 | -6.731892E-07 | -3.530358E-09 | -2.716428E-11 | 1.264335E-12 | -6.306011E-15 |
| 4 | -0.5867691 | -5.327326E-04 | 9.39822E-07 | 7.394151E-08 | -3.111966E-09 | -1.766775E-10 | 6.39384E-16 |
| 5 | -2.194192 | -1.071668E-04 | 1.829093E-06 | 4.138303E-08 | 2.891616E-10 | -6.993999E-11 | -1.074549E-15 |
| 6 | -5.332142 | -5.621117E-04 | 4.686561E-05 | -2.648136E-06 | 8.654276E-08 | 2.030168E-11 | -2.623768E-19 |
| 8 | -1.820742 | 1.366355E-03 | 3.475834E-05 | -6.462562E-07 | 6.372447E-08 | 1.276437E-17 | 1.198977E-18 |
| 9 | -31.26614 | -1.591155E-03 | 1.192688E-04 | -3.186547E-06 | -9.841871E-08 | 8.001695E-12 | -3.759464E-18 |
| 10 | -1.940813 | -1.408259E-03 | 2.786411E-05 | 5.222525E-06 | -5.617882E-07 | -9.150074E-17 | 4.276341E-18 |
| 11 | -6.973946 | 2.264427E-03 | -2.294631E-05 | 1.294146E-05 | 1.341617E-07 | -1.878201E-16 | 3.844848E-18 |
| 12 | -12.96745 | 2.488044E-03 | 3.023923E-04 | -9.071695E-06 | -1.312266E-07 | -1.990954E-17 | 4.233951E-18 |
| 13 | 50 | 2.149299E-03 | 2.393012E-04 | 4.483743E-05 | -3.008351E-06 | 1.458525E-16 | 4.892837E-18 |
| 14 | -8.912197 | -3.242087E-03 | -1.413817E-04 | -2.427665E-06 | 5.119703E-07 | -2.375686E-12 | -5.182299E-18 |
| 15 | -50 | -2.54125E-03 | -1.032062E-04 | -5.536322E-06 | 4.096858E-07 | 4.556038E-12 | -4.985547E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6575 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.88 | mm | 0.183 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.422 | mm | 0.0674 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.226 | mm | 0.114 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.498 | mm | 0.052 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.422 | mm | 0.0354 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.074 | mm | 0.105 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.991 | mm | 0.0959 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.45894): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
