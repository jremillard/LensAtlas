# Camera lens, 8 elements, 21.999 mm, f/4.1

- lens: US12596240B2/embodiment-1
- source: US12596240B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.999
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by BEIJING XIAOMI MOBILE SOFTWARE CO., LTD. from the patent "Optical system and
photographing device having optical system". It has 8 elements and 16 aspheric surfaces. The focal
length is 21.999 mm at f/4.1.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.837 | 0.889 | 1.5731 / 37.65 | element 1, asphere |
| 2 | -20.302 | 1.869 | air | asphere |
| 3 | -11.842 | 0.4 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 8.631 | 0.4 | air | asphere |
| 5 | 7.439 | 0.701 | 1.5445 / 55.96 | element 3, asphere |
| 6 | -1016.183 | 0.459 | air | asphere |
| 7 | -244.855 | 1.007 | 1.5445 / 55.96 | element 4, asphere |
| 8 | -4.791 | 1 | air | stop, asphere |
| 9 | -23.864 | 0.4 | 1.5445 / 55.96 | element 5, asphere |
| 10 | 3.953 | 2.049 | air | asphere |
| 11 | 7.996 | 0.959 | 1.6714 / 19.27 | element 6, asphere |
| 12 | 20.258 | 6.022 | air | asphere |
| 13 | -26.885 | 0.6 | 1.6714 / 19.27 | element 7, asphere |
| 14 | -127.054 | 1.443 | air | asphere |
| 15 | -14.148 | 1.06 | 1.5731 / 37.65 | element 8, asphere |
| 16 | -18.241 | 1.822 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1639E-05 | 6.0054E-05 | 8.6396E-06 | -2.2041E-07 |
| 2 | 0 | 5.8633E-04 | 7.3252E-05 | 7.4744E-06 | -5.8661E-07 |
| 3 | 0 | -7.0037E-04 | -1.9898E-04 | -1.8774E-05 | 2.9685E-07 |
| 4 | 0 | -1.1742E-03 | -1.9647E-04 | -2.4243E-05 | 5.3635E-06 |
| 5 | 0 | -1.2977E-03 | -9.0202E-05 | -2.2704E-06 | 9.5701E-07 |
| 6 | 0 | 1.037E-03 | 1.7134E-05 | 2.3538E-06 | -1.74E-06 |
| 7 | 0 | -5.1023E-04 | -4.747E-06 | -9.8158E-06 | 3.7361E-07 |
| 8 | 0 | -2.8113E-04 | -5.1933E-05 | -6.3363E-06 | 3.654E-07 |
| 9 | 0 | 8.8416E-03 | -1.497E-03 | 1.9667E-04 | -1.3207E-05 |
| 10 | 0 | 7.6657E-03 | -7.8779E-04 | 1.242E-04 | -4.5422E-06 |
| 11 | 0 | -6.0882E-03 | 3.6197E-04 | -4.1107E-05 | 2.7115E-06 |
| 12 | 0 | -6.6253E-03 | 2.4105E-04 | -3.3557E-05 | 1.3859E-06 |
| 13 | 0 | 2.0583E-04 | 2.7586E-04 | -2.5465E-05 | -2.7532E-07 |
| 14 | 0 | 1.4314E-03 | 3.1864E-04 | -8.5224E-06 | -1.12E-06 |
| 15 | 0 | -4.2498E-04 | 1.1331E-04 | 1.8972E-05 | -8.916E-07 |
| 16 | 0 | -1.8677E-03 | 9.7671E-05 | -1.752E-07 | 2.0773E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.999 | mm | 0.088 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 4 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
