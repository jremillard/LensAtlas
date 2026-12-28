# Camera lens, 9 elements, 16.43 mm, f/1.85

- lens: US9791665B2/example-6
- source: US9791665B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.43
- f_number: 1.85
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 16.43 mm at f/1.85, with a half field of 41.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.54278 | 1.4 | 1.59282 / 68.62 | element 1 |
| 2 | 15 | 3.885 | air |  |
| 3 | 23.97551 | 1.449 | 1.43875 / 94.94 | element 2, asphere |
| 4 | 11.50548 | 20.842 | air | asphere |
| 5 | 26.80074 | 2.737 | 1.80809 / 22.76 | element 3 |
| 6 | 59.97779 | 4.046 | 1.437 / 95.1 | element 4 |
| 7 | -29.64569 | 2.189 | air |  |
| 8 | infinity | 4.549 | air | stop |
| 9 | -18.61586 | 1.3 | 1.68893 / 31.16 | element 5 |
| 10 | 18.61586 | 5.506 | 1.497 / 81.61 | element 6 |
| 11 | -28.08973 | 0.163 | air |  |
| 12 | 28.88723 | 3.813 | 1.55332 / 71.68 | element 7 |
| 13 | -97.45766 | 0.15 | air |  |
| 14 | 122.38861 | 3.464 | 1.6779 / 54.89 | element 8, asphere |
| 15 | -27.79797 | 1 | air | asphere |
| 16 | 30.34694 | 1.3 | 1.58913 / 61.25 | element 9 |
| 17 | 16.04876 | 21.706 | air |  |
| 18 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 2.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0400164E-04 | -9.0476901E-07 | 3.9082158E-09 | 3.1061581E-12 | -5.4728707E-14 | -1.978394E-16 | 1.0334147E-18 |
| 4 | 0 | 7.9454147E-05 | -1.129835E-06 | 7.1593164E-09 | -3.4240628E-10 | 7.7731356E-12 | -8.9298218E-14 | 4.7779905E-16 |
| 14 | 0 | -3.3922803E-05 | 2.1901468E-09 | 1.1470998E-08 | -7.6059398E-10 | 2.624647E-11 | -5.1191782E-13 | 5.6865629E-15 |
| 15 | 0 | 1.0081507E-05 | -2.9741676E-07 | 1.0283021E-08 | -1.528697E-10 | 8.8540216E-13 | 1.073675E-15 | 4.6492192E-18 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 9.6795547E-21 | -4.1306684E-23 |
| 4 | -7.1504662E-19 | -2.2785618E-21 |
| 14 | -3.3481402E-17 | 8.1214649E-20 |
| 15 | -4.4318522E-19 | 2.2293327E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.43 | mm | 0.0657 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.314 | mm | 0.105 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
