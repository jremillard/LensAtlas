# Telephoto lens, 6 elements, 32.32 mm, f/3.5

- lens: US11391928B2/embodiment-7
- source: US11391928B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.32
- f_number: 3.5
- half_field_deg: 11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 32.32 mm at f/3.5, with a half field of 11 degrees.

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
- Half field: 11.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.054 | air | stop |
| 2 | 9.137 | 1.766 | 1.544 / 56 | element 1, asphere |
| 3 | 146.277 | 0.503 | air | asphere |
| 4 | 19.761 | 0.893 | 1.71 / 15 | element 2, asphere |
| 5 | 10.835 | 0.264 | air | asphere |
| 6 | 27.139 | 1.06 | 1.544 / 56 | element 3, asphere |
| 7 | 41.741 | 0.08 | air | asphere |
| 8 | 15.274 | 0.517 | 1.544 / 56 | element 4, asphere |
| 9 | 11.997 | 2.222 | air | asphere |
| 10 | 25.744 | 1.571 | 1.686 / 18.4 | element 5, asphere |
| 11 | 88.735 | 0.635 | air | asphere |
| 12 | 6.464 | 1.228 | 1.535 / 56.3 | element 6, asphere |
| 13 | 4.427 | 14.28 | air | asphere |
| 14 | infinity | 0.537 | 1.517 / 64.2 |  |
| 15 | infinity | 3.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.01902 | 8.2798E-05 | -1.3106E-05 | 7.9674E-07 | -3.1972E-08 | 5.7254E-10 | -2.4087E-11 | 0 |
| 3 | 50 | 1.5936E-04 | 2.46E-05 | -4.4893E-07 | -6.4245E-08 | 2.9389E-09 | -5.6092E-11 | 0 |
| 4 | -1.5077 | -2.523E-03 | 2.9522E-04 | -2.2267E-05 | 9.7434E-07 | -2.0713E-08 | 1.5926E-10 | 0 |
| 5 | 1.1611 | -4.0904E-03 | 6.1389E-04 | -5.9837E-05 | 3.245E-06 | -8.7509E-08 | 9.2048E-10 | 0 |
| 6 | 25.395 | -3.3677E-04 | 2.8925E-04 | -3.2547E-05 | 1.6962E-06 | -3.496E-08 | -1.9281E-10 | 9.0098E-12 |
| 7 | 23.523 | -2.9595E-04 | -8.4061E-06 | 8.0981E-07 | -1.1002E-08 | -2.4002E-09 | 2.0646E-11 | 0 |
| 8 | -44.973 | 1.606E-04 | 3.7495E-07 | -8.9053E-07 | 2.3313E-08 | 2.7492E-09 | -6.5191E-11 | 0 |
| 9 | -8.6355 | 5.7985E-04 | 1.4755E-05 | -4.6586E-06 | 7.1212E-07 | -5.8933E-08 | 2.6194E-09 | -4.6617E-11 |
| 10 | 4.6879 | 1.6379E-03 | -1.8998E-04 | 2.1296E-05 | -1.5239E-06 | 6.8137E-08 | -1.5235E-09 | 1.0968E-11 |
| 11 | 50 | 1.8616E-03 | -2.7202E-04 | 3.6028E-05 | -3.0811E-06 | 1.6521E-07 | -4.5178E-09 | 4.3543E-11 |
| 12 | -5.1148 | -2.3148E-03 | -1.7706E-04 | 2.7067E-05 | -2.5341E-06 | 1.5255E-07 | -5.1054E-09 | 6.6018E-11 |
| 13 | -3.036 | -2.2509E-03 | 2.1003E-05 | 5.9971E-07 | 1.4607E-07 | -1.5228E-08 | 5.1521E-10 | -6.2414E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.32 | mm | 0.129 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.84 | mm | 0.143 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -35.25 | mm | 0.282 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 139.13 | mm | 1.11 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -108.92 | mm | 0.871 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 52.33 | mm | 0.419 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -33.27 | mm | 0.266 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.0 deg | 6.45 | mm | 0.129 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
