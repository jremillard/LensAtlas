# Camera lens, 11 elements, 0.71645 mm, f/3.6623

- lens: US12117602B2/table-17
- source: US12117602B2
- example: TABLE-US-00017 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.71645
- f_number: 3.6623
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 0.71645
mm at f/3.6623.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18 from surface 1.
- Stop: surface 9.
- F-number 3.6623 (focal length divided by entrance pupil diameter).
- Field: image heights up to 0.812.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.88300 / 40.76 | element 1 |
| 2 | 1.0490 | 0.9609 | air | asphere |
| 3 | infinity | 0.25 | 1.83400 / 37.16 | element 2 |
| 4 | 2.9201 | 0.39 | air |  |
| 5 | 1.8022 | 0.4386 | 1.49700 / 81.54 | element 3, asphere |
| 6 | 2.4247 | 1.03852 | air | asphere |
| 7 | infinity | 1 | 1.49400 / 75.01 | element 4 |
| 8 | infinity | 0.2338 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 1.8323 | 0.6035 | 1.76182 / 26.52 | element 5 |
| 11 | -1.3953 | 0.3644 | 1.81600 / 46.62 | element 6 |
| 12 | 1.8982 | 0.273 | air |  |
| 13 | 2.5712 | 0.7054 | 1.49700 / 81.54 | element 7 |
| 14 | -1.3610 | 0.25 | 1.80518 / 25.42 | element 8 |
| 15 | -3.7471 | 0.1 | air |  |
| 16 | 3.6004 | 0.6856 | 1.43875 / 94.66 | element 9 |
| 17 | -2.5684 | 0.25 | 1.80518 / 25.42 | element 10 |
| 18 | infinity | 0.1 | air |  |
| 19 | 3.5622 | 0.8149 | 1.43875 / 94.66 | element 11, asphere |
| 20 | -2.0300 | 0.65 | air | asphere |
| 21 | infinity | 0.2 | 1.51633 / 64.14 | filter or cover glass |
| 22 | infinity | 0.18 | air |  |
| 23 | infinity | 4.3 | 1.63854 / 55.38 | filter or cover glass |
| 24 | infinity | 0.35 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0.0518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -4.6518 | 3.5553E-01 | -3.7848E-01 | 4.1948E-01 | -3.1048E-01 | 1.06E-01 |
| 5 | 0 | -1.1803E-01 | -3.8081E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.0644E-01 | -4.1513E-02 | 0 | 0 | 0 |
| 19 | 0 | -2.5373E-02 | 0 | 0 | 0 | 0 |
| 20 | 0 | 2.0486E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.71645 | mm | 0.00287 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table has d4 and d6 for the two moving spaces; 0.39 and 1.03852 are the values for the far
  object, 18 mm away (TABLE-US-00018). For the near object at 2.5 mm they are 0.94593 and 0.48259.
- A12 of surface 2 is printed as "1.06/4E-01": one digit is not readable, so 1.06E-01 is used.
