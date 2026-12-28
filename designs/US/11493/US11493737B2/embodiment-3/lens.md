# Wide-angle lens, 7 elements, 6.355 mm, f/1.4

- lens: US11493737B2/embodiment-3
- source: US11493737B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.355
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 6.355 mm at
f/1.4, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.311305804 | 0.508 | 2.001 / 29.13 | element 1 |
| 2 | 23.41806008 | 0.126 | air |  |
| 3 | infinity | -0.043 | air | stop |
| 4 | 11.94686699 | 0.312 | 1.661 / 20.4 | element 2, asphere |
| 5 | 6.022274725 | 0.676 | air | asphere |
| 6 | 270.2166058 | 0.755 | 1.565 / 58 | element 3, asphere |
| 7 | -26.68005308 | 0.288 | air | asphere |
| 8 | 20.95347426 | 0.648 | 1.565 / 58 | element 4, asphere |
| 9 | -13.42832242 | 0.05 | air | asphere |
| 10 | 4129.910969 | 0.628 | 1.661 / 20.4 | element 5, asphere |
| 11 | 18.530658 | 0.372 | air | asphere |
| 12 | -7.243535019 | 3.817 | 1.565 / 58 | element 6, asphere |
| 13 | -2.592850156 | 0.05 | air | asphere |
| 14 | 2.968936109 | 1.153 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.670069327 | 1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.253312E-03 | 3.398044E-04 | 1.13692E-05 | -5.168602E-06 |
| 5 | 0 | -6.030777E-03 | 4.914265E-04 | -6.732066E-05 | 1.335946E-06 |
| 6 | 0 | -2.602597E-03 | -4.484766E-04 | 1.772027E-05 | -1.910603E-05 |
| 7 | 0 | -1.015339E-02 | -4.346792E-04 | 6.918318E-05 | -1.437532E-05 |
| 8 | -50 | -6.803E-03 | -1.898055E-03 | 2.285804E-04 | -1.482606E-05 |
| 9 | 18.73906 | -1.290747E-03 | -1.790949E-03 | 3.203321E-04 | -2.422894E-05 |
| 10 | -50 | -1.035629E-02 | -1.125479E-04 | 7.22413E-05 | -1.012852E-05 |
| 11 | -13.78096 | -4.041872E-03 | -1.28206E-04 | 1.001941E-05 | 1.103937E-10 |
| 12 | -23.81318 | -1.491752E-03 | 5.203381E-05 | 8.022353E-06 | -2.830216E-07 |
| 13 | -2.3411 | -2.388974E-03 | -2.123265E-05 | -1.089346E-06 | 1.828801E-07 |
| 14 | -5.380286 | -1.223476E-03 | -1.198723E-04 | 5.190853E-06 | -8.643538E-08 |
| 15 | -3.054417 | -2.278114E-03 | 4.648209E-05 | -5.266812E-07 | -6.123372E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3551 | mm | 0.0254 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.39 | mm | 0.0831 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.604 | mm | 0.149 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 42.882 | mm | 0.343 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.538 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.917 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.494 | mm | 0.044 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.877 | mm | 0.071 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -18.7652): printed -18.604 vs -18.765 from the data;
  matches n about 1.667 instead of the printed 1.661.
- **Doubtful value** `f_element5` (calculated -28.1623): printed -27.917 vs -28.162 from the data;
  matches n about 1.667 instead of the printed 1.661.
