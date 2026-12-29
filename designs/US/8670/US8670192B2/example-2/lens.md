# Camera lens, 5 elements, 4.94 mm

- lens: US8670192B2/example-2
- source: US8670192B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.94
- f_number: 1.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.94 mm.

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
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.1647 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3716 | 1.7789 | air |  |
| 3 | 6.8045 | 3.4856 | 1.804 / 46.6 | element 2 |
| 4 | -6.6946 | 0.3309 | air |  |
| 5 | infinity | 1.9516 | air | stop |
| 6 | -2.8582 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.4984 | 0.15 | air | asphere |
| 8 | 4.4629 | 1.7309 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.4406 | 0.2 | air | asphere |
| 10 | 6.2267 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -17.0396 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.5523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.4211837E-03 | -6.6506399E-04 | -3.3063392E-04 | -1.3399201E-05 | 4.2381676E-05 | 2.1247127E-05 | -3.7023348E-05 |
| 7 | -1 | -1.782038E-03 | -1.544117E-03 | -2.6462657E-04 | 7.5208098E-05 | 9.1039949E-06 | -1.9756776E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.0932246E-04 | 3.5133445E-03 | 2.9781696E-05 | -4.7734893E-05 | -1.8416536E-05 | -4.2864122E-07 | -1.3917747E-05 |
| 9 | -6.247 | -4.1032088E-03 | -2.1019828E-04 | 2.3298508E-05 | 2.8532085E-04 | 6.582785E-05 | 4.5148009E-05 | 0 |
| 10 | -1 | -3.4705258E-03 | -3.904806E-04 | -1.986714E-05 | 2.9613758E-06 | 3.5450799E-05 | 4.1612595E-05 | 0 |
| 11 | -1 | 2.4005343E-03 | 2.7149844E-04 | -1.228362E-04 | -1.0031051E-04 | 1.5002814E-05 | 7.2667201E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -4.1007793E-06 |
| 7 | -1.4400348E-05 |
| 8 | 7.1683756E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
