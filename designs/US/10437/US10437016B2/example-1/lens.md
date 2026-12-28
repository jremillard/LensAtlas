# Camera lens, 9 elements, 12.01 mm, f/2

- lens: US10437016B2/example-1
- source: US10437016B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.01
- f_number: 2
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 12.01 mm at f/2, with a half field of 25.5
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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.83562 | 1 | 1.90366 / 31.31 | element 1 |
| 2 | 6.99091 | 3.182 | air |  |
| 3 | 61.98746 | 1.645 | 1.53391 / 55.87 | element 2, asphere |
| 4 | 14.43584 | 3.022 | air | asphere |
| 5 | 18.42163 | 10 | 1.834 / 37.16 | element 3 |
| 6 | -13.22022 | 1.566 | 1.51742 / 52.43 | element 4 |
| 7 | 29.82262 | 3.935 | air |  |
| 8 | infinity | 0.5 | air | stop |
| 9 | 10.16723 | 3.847 | 1.7725 / 49.6 | element 5 |
| 10 | -225.33523 | 0.1 | air |  |
| 11 | -376.41576 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 12.54542 | 1.039 | air |  |
| 13 | infinity | 5.752 | 1.618 / 63.33 | element 7 |
| 14 | -6.19663 | 1.83 | 1.8 / 29.84 | element 8 |
| 15 | -12.78905 | 0.234 | air |  |
| 16 | 13.49042 | 2.364 | 1.53391 / 55.87 | element 9, asphere |
| 17 | 17.26842 | 5 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 6.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.9388939E-19 | 3.4810087E-04 | 8.1741868E-05 | 5.2900992E-05 | -2.9760433E-05 | -1.3440509E-07 | 1.9541905E-06 |
| 4 | 0 | 0 | -5.9275763E-04 | 1.0757143E-03 | -3.9103308E-04 | 1.5842551E-05 | 2.551789E-05 | -5.3992076E-06 |
| 16 | 0 | 2.0383001E-18 | -1.1310106E-03 | 4.9024198E-04 | -1.1083102E-04 | -3.6126998E-05 | 1.3683629E-05 | 1.1810234E-06 |
| 17 | 0 | 6.9388939E-19 | -6.3914091E-04 | 1.545773E-05 | 6.8293275E-05 | -4.5677841E-05 | 3.8084317E-06 | 2.7991788E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.4468915E-07 | -6.0130002E-08 | 6.0633586E-09 | 1.0428727E-09 | -1.099245E-10 | -1.0436296E-11 | 1.0129092E-12 |
| 4 | -4.1212356E-07 | 2.3443076E-07 | -7.8401978E-09 | -4.8035027E-09 | 3.9356177E-10 | 5.2706647E-11 | -6.0304373E-12 |
| 16 | -7.2957209E-07 | -2.2137803E-08 | 2.1501033E-08 | 2.4538411E-10 | -3.702159E-10 | -1.5591446E-12 | 3.7000591E-12 |
| 17 | -4.7132806E-07 | -8.2712995E-08 | 1.7717389E-08 | 1.3882993E-09 | -3.3508292E-10 | -1.3484271E-11 | 3.4525756E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 5.6214703E-14 | -4.5724991E-15 | -1.2619718E-16 | 7.8042185E-18 |
| 4 | -2.9943536E-13 | 4.2050227E-14 | 6.9331013E-16 | -1.1309025E-16 |
| 16 | 5.0635543E-15 | -1.9871592E-14 | -6.0048612E-18 | 4.4334504E-17 |
| 17 | 7.0663743E-14 | -1.8507095E-14 | -1.547395E-16 | 4.0461628E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.01 | mm | 0.048 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
