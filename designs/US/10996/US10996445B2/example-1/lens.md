# Camera lens, 11 elements, 35.166 mm, f/2.9

- lens: US10996445B2/example-1
- source: US10996445B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.166
- f_number: 2.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 35.166 mm at f/2.9, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.60207 | 2.4 | 1.95906 / 17.47 | element 1 |
| 2 | 23.11175 | 6.08 | air |  |
| 3 | 91.66686 | 2.4 | 1.43875 / 94.66 | element 2 |
| 4 | 30.59561 | 2.5 | air |  |
| 5 | 33.38914 | 4.38 | 1.58313 / 59.42 | element 3, asphere |
| 6 | 39.47382 | 6.8 | air | asphere |
| 7 | 42.48762 | 6.75 | 2.00272 / 19.32 | element 4 |
| 8 | 439.97431 | 4.002 | air |  |
| 9 | -60.29184 | 3.16 | 1.59551 / 39.23 | element 5 |
| 10 | 37.80471 | 5.4 | 1.8707 / 40.73 | element 6 |
| 11 | -66.30143 | 4.74 | air |  |
| 12 | infinity | 9.3 | air | stop |
| 13 | -20.13418 | 2.4 | 1.71736 / 29.51 | element 7 |
| 14 | 46.79875 | 6.01 | 1.62041 / 60.37 | element 8 |
| 15 | -27.26968 | 0.3 | air |  |
| 16 | 58.32567 | 8.5 | 1.58313 / 59.42 | element 9, asphere |
| 17 | -29.83305 | 1.89 | air | asphere |
| 18 | -91.02783 | 3.03 | 1.673 / 38.15 | element 10 |
| 19 | 34.75436 | 8.91 | 1.55032 / 75.5 | element 11 |
| 20 | -1020.11005 | 36.564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.9108902E-05 | -6.569636E-07 | 6.644714E-08 | 9.5686101E-10 | -9.0535875E-11 | -7.2528545E-12 | 2.0308526E-13 |
| 6 | 0 | 9.4867414E-06 | 9.3518429E-07 | -7.6229283E-08 | 4.8103767E-09 | 1.9980153E-11 | -4.2630287E-12 | -1.5833153E-13 |
| 16 | 0 | 8.9815326E-07 | 5.5800197E-08 | -4.2740512E-09 | 4.2285581E-09 | -9.3166217E-11 | -6.4390945E-12 | 7.464979E-13 |
| 17 | 0 | 1.8727691E-05 | -1.4860859E-06 | 2.072831E-07 | -9.1907505E-09 | -3.1722782E-10 | 6.2125798E-11 | -1.2012253E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | 2.207981E-14 | 1.2975447E-15 | 9.1405098E-17 | -2.2287682E-18 | -5.6941327E-19 | 1.7124989E-20 | -7.5930697E-22 |
| 6 | -2.691809E-15 | 1.2200426E-15 | 6.9243203E-17 | 1.3961612E-17 | -7.7610347E-20 | -1.2543219E-21 | -1.2558045E-21 |
| 16 | -6.8190266E-15 | -4.8698015E-16 | -5.5859434E-18 | -5.2429182E-18 | 2.9262877E-19 | 4.6954749E-20 | -7.4301837E-22 |
| 17 | -7.2502082E-14 | 4.2494414E-15 | -3.2100895E-17 | 2.667993E-18 | -1.5465349E-19 | -1.1659948E-20 | -5.0538731E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | -4.0627671E-23 | 2.1453597E-24 | 3.0957365E-25 |
| 6 | -3.0196828E-22 | -2.0306777E-23 | 2.7576274E-24 |
| 16 | -6.6576677E-23 | -9.0990051E-25 | 6.3096388E-26 |
| 17 | 4.1137382E-23 | -1.9390471E-24 | 5.2842225E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.166 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.564 | mm | 0.146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
