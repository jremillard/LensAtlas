# Miniature camera lens, 6 elements, 6.582 mm, f/1.6

- lens: US10139590B2/example-2
- source: US10139590B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.582
- f_number: 1.6
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.582 mm at f/1.6, with a
half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.87058 | 0.84 | 1.58913 / 61.13 | element 1 |
| 2 | 6.06399 | 1.55 | air |  |
| 3 | infinity | 2.484 | 1.53156 / 55.12 | element 2, asphere |
| 4 | -8.1108 | 1.111 | air | asphere |
| 5 | infinity | -0.232 | air | stop |
| 6 | 10.32025 | 3.417 | 1.755 / 52.32 | element 3 |
| 7 | -10.32023 | 0.28 | air |  |
| 8 | 13.3176 | 0.753 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 4.5764 | 0.1 | air | asphere |
| 10 | 7.10608 | 4.037 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -8.83097 | 0.446 | air | asphere |
| 12 | -15.94691 | 2 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 19.05843 | 0.3 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -8.3520549E-04 | -1.5698433E-03 | 1.5222118E-03 | -4.1651966E-04 | -1.6662525E-04 | 1.1790947E-04 |
| 4 | -4.4978006 | 1.8645569E-18 | -2.7977619E-03 | 1.3841842E-03 | -9.546863E-04 | 3.281795E-04 | 6.429152E-05 | -7.4566204E-05 |
| 8 | -5.7768349 | -3.4986119E-18 | -1.0322633E-02 | -1.5384476E-03 | 1.8011334E-03 | 8.4955728E-05 | -1.4294059E-04 | 7.6389451E-07 |
| 9 | -0.09019473 | 5.2138622E-17 | -1.0592209E-02 | -2.7026012E-03 | 6.9116202E-04 | 9.7201545E-04 | -5.1488084E-05 | -1.5500939E-04 |
| 10 | 0.3129546 | 1.8794657E-17 | 3.9946016E-03 | -7.2892168E-04 | -2.2055431E-03 | 1.1419096E-03 | 1.99857E-04 | -1.9116405E-04 |
| 11 | -5.8456078 | 2.4643998E-17 | 4.1432701E-03 | 1.1768742E-03 | -2.1924793E-03 | 4.6029745E-04 | 2.378218E-04 | -1.0016543E-04 |
| 12 | -4.4000692 | 0 | -2.0846435E-03 | 3.6167462E-03 | -3.6003465E-03 | 5.0697266E-04 | 4.8487858E-04 | -2.1341143E-04 |
| 13 | -1.73051826 | 2.6530136E-16 | 2.7409824E-04 | -2.8428064E-03 | 2.4218724E-03 | -7.1922721E-04 | -3.3064899E-04 | 2.6229797E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.9112962E-06 | -9.5642771E-06 | 1.4569379E-06 | 3.315215E-07 | -7.1942896E-08 | -4.2030381E-09 | 1.1476037E-09 |
| 4 | 9.335698E-06 | 5.235671E-06 | -1.2244922E-06 | -1.4838599E-07 | 4.9539889E-08 | 1.425359E-09 | -6.8029517E-10 |
| 8 | 5.0762253E-06 | 2.1337984E-07 | -1.3920351E-07 | -1.2959285E-08 | 2.8105455E-09 | 2.1965619E-10 | -3.0529027E-11 |
| 9 | 1.9966755E-05 | 7.6889792E-06 | -9.1736376E-07 | -2.5055445E-07 | 2.1354092E-08 | 3.0451276E-09 | -8.5305488E-11 |
| 10 | 6.4689744E-06 | 1.1909862E-05 | -1.0774623E-06 | -3.6971697E-07 | 4.4410282E-08 | 4.1906494E-09 | -5.7324597E-10 |
| 11 | -1.4446866E-05 | 7.181114E-06 | 1.1384151E-06 | -2.5217558E-07 | -4.8213941E-08 | 3.2139965E-09 | 7.477484E-10 |
| 12 | -1.3884075E-05 | 2.0585538E-05 | -1.2628637E-06 | -8.093082E-07 | 9.4206743E-08 | 1.1534656E-08 | -1.7511888E-09 |
| 13 | -3.2861378E-05 | -1.2381815E-05 | 2.4713816E-06 | 4.1472167E-07 | -9.5292465E-08 | -4.5905135E-09 | 1.1984126E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.582 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.912 | mm | 0.0156 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
