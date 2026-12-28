# Telephoto lens, 6 elements, 25.8 mm, f/3.25

- lens: US11391928B2/embodiment-10
- source: US11391928B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.8
- f_number: 3.25
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 25.8 mm at f/3.25, with a half field of 11.5 degrees.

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
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.816 | air | stop |
| 2 | 9.133 | 2.77 | 1.534 / 56 | element 1, asphere |
| 3 | 183.818 | 0.464 | air | asphere |
| 4 | 10.102 | 0.959 | 1.679 / 18.4 | element 2, asphere |
| 5 | 6.056 | 0.402 | air | asphere |
| 6 | 19.604 | 0.55 | 1.544 / 56 | element 3, asphere |
| 7 | 5.638 | 0.587 | air | asphere |
| 8 | 20.765 | 2.137 | 1.544 / 56 | element 4, asphere |
| 9 | -6.309 | 0.08 | air | asphere |
| 10 | -48.107 | 0.666 | 1.686 / 18.4 | element 5, asphere |
| 11 | -35.551 | 0.08 | air | asphere |
| 12 | 4.08 | 0.6 | 1.534 / 56 | element 6, asphere |
| 13 | 2.967 | 11.628 | air | asphere |
| 14 | infinity | 0.438 | 1.517 / 64.2 |  |
| 15 | infinity | 6.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.063129 | 7.9646E-05 | -2.4825E-05 | 1.7704E-06 | -1.5886E-07 | 3.5965E-09 | -2.9201E-11 | 0 |
| 3 | 50 | 1.5686E-03 | 6.57E-05 | -5.7525E-06 | -4.8161E-07 | 3.9205E-08 | -8.231E-10 | 0 |
| 4 | 0.27507 | -4.2762E-03 | 8.0553E-04 | -9.388E-05 | 6.1259E-06 | -1.9725E-07 | 2.3257E-09 | 0 |
| 5 | 0.027952 | -7.5218E-03 | 1.7031E-03 | -2.5341E-04 | 2.0772E-05 | -8.3956E-07 | 1.2859E-08 | 0 |
| 6 | 12.46 | 2.3303E-04 | 8.1155E-04 | -1.3368E-04 | 1.0546E-05 | -3.451E-07 | -2.2535E-09 | 2.4317E-10 |
| 7 | 0.66885 | -1.2274E-03 | 5.3599E-05 | 1.6548E-06 | -1.8284E-07 | -3.8026E-08 | 5.8124E-10 | 0 |
| 8 | 15.002 | 2.1618E-03 | 6.6543E-06 | -1.9768E-06 | -1.3919E-07 | 1.9514E-08 | -6.3502E-10 | 0 |
| 9 | -13.489 | 2.0585E-03 | 4.4262E-06 | -2.5347E-05 | 5.2769E-06 | -5.4466E-07 | 2.8757E-08 | -5.8117E-10 |
| 10 | -90 | 2.6174E-03 | -5.9614E-04 | 9.1659E-05 | -9.713E-06 | 6.5145E-07 | -1.9039E-08 | 6.537E-11 |
| 11 | -20.528 | 2.0992E-03 | -7.3804E-04 | 1.4823E-04 | -1.975E-05 | 1.6092E-06 | -6.6215E-08 | 1.0047E-09 |
| 12 | -6.9645 | -8.8972E-04 | -7.0061E-04 | 1.1407E-04 | -1.5526E-05 | 1.4214E-06 | -7.094E-08 | 1.4011E-09 |
| 13 | -4.8956 | -3.515E-03 | -2.6797E-05 | -6.8389E-06 | 1.6108E-06 | -9.9928E-08 | 1.3336E-09 | 3.2541E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.8 | mm | 0.103 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.89 | mm | 0.143 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.62 | mm | 0.197 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.76 | mm | 0.118 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.15 | mm | 0.0732 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 194.33 | mm | 1.55 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.08 | mm | 0.201 | printed | TABLE-US-00027 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.5 deg | 5.25 | mm | 0.105 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
