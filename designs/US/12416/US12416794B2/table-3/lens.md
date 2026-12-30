# Camera lens, 13 elements, 87.8766 to 25.9505 mm, f/2.9 to 8.7

- lens: US12416794B2/table-3
- source: US12416794B2
- example: TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 87.8766 to 25.9505
- f_number: 2.9 to 8.7
- half_field_deg: 12.9523 to 5.1482
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 87.8766 to 25.9505 mm at f/2.9 to 8.7, with a
half field of 12.9523 to 5.1482 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 87.8766 | 2.9 | 12.9523 | infinity | 0 | 1.5 | 21.0666 | 2.2 | 12.7945 |
| 2 | 39.7703 | 5.85 | 8.4795 | 63.418 | -0.9999 | 8.9551 | 13.6116 | 11.9944 | 3 |
| 3 | 25.9505 | 8.7 | 5.1482 | 27.465 | -2.001 | 18.0666 | 4.5 | 21.106 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.1640 | 3.8639 | 1.92286 / 20.88 | element 1 |
| 2 | -784.3577 | 1 | 1.49700 / 81.61 | element 2 |
| 3 | 27.5834 | 17.1841 | air |  |
| 4 | 163.4552 | 6.9948 | 1.49700 / 81.61 | element 3 |
| 5 | -33.5015 | 0.9133 | air |  |
| 6 | -29.4497 | 1 | 1.84666 / 23.78 | element 4 |
| 7 | -57.3774 | 0.2 | air |  |
| 8 | 49.1121 | 9.1606 | 1.59282 / 68.62 | element 5, asphere |
| 9 | -35.5559 | d9 | air | asphere |
| 10 | -85.4429 | 0.8 | 1.55560 / 68.54 | element 6 |
| 11 | 36.4897 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 90.9642 | 0.8 | 1.84666 / 23.78 | element 7 |
| 14 | 32.0307 | 3.2946 | air |  |
| 15 | 266.9782 | 3.7448 | 1.82748 / 39.97 | element 8 |
| 16 | -54.3529 | 0.2 | air |  |
| 17 | 28.2447 | 7.5604 | 1.43700 / 95.10 | element 9 |
| 18 | -41.2961 | d18 | air |  |
| 19 | 463.2052 | 2.2 | 1.84666 / 23.78 | element 10 |
| 20 | -53.0340 | 0.8 | 1.77899 / 48.54 | element 11 |
| 21 | 22.5173 | d21 | air |  |
| 22 | 47.1906 | 5.6024 | 1.57279 / 42.61 | element 12 |
| 23 | -29.6587 | 2.2428 | air |  |
| 24 | -29.5772 | 1 | 1.56133 / 63.85 | element 13 |
| 25 | 39.5661 | 34.3772 | air |  |
| 26 | infinity | 2.5 | 1.51633 / 64.14 | prism, filter or cover glass |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.99576E-06 | -7.78596E-10 | -1.67883E-12 | 5.30277E-15 |
| 9 | 0 | 5.38841E-06 | -2.33885E-09 | 2.70945E-12 | 2.47653E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.8766 | mm | 0.352 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0439 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.7703 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
<<<<<<< HEAD
| m_2 | magnification | position 2 | -0.9999 |  | 0.012 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25.9505 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| m_3 | magnification | position 3 | -2.001 |  | 0.024 | printed | TABLE-US-00003 or the text next to it |
=======
| bf_2 | paraxial image distance from the last surface | position 2, object at 63.418 mm | 1 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25.9505 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial image distance from the last surface | position 3, object at 27.465 mm | 1 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
>>>>>>> origin/check-part-169

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Near positions: the object distance follows from the printed image distance. The magnification
  that belongs to it is printed in the patent.
