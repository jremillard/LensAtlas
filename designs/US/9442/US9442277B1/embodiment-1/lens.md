# Wide-angle lens, 7 elements, 2.708 mm, f/2.85

- lens: US9442277B1/embodiment-1
- source: US9442277B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.708
- f_number: 2.85
- half_field_deg: 74.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AO Ether Optronics (Shenzhen) Limited from the patent "Wide-angle lens". It has
7 elements and 4 aspheric surfaces. The focal length is 2.708 mm at f/2.85, with a half field of
74.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.451 | 0.725 | 1.806 / 40.9 | element 1 |
| 2 | 4.696 | 1.916 | air |  |
| 3 | 7.285 | 0.978 | 1.809 / 40.4 | element 2, asphere |
| 4 | 2.238 | 1.66 | air | asphere |
| 5 | 16.605 | 5.619 | 1.834 / 37.2 | element 3 |
| 6 | -7.274 | 1.792 | air |  |
| 7 | infinity | -0.06 | air | stop |
| 8 | 5.882 | 1.885 | 1.639 / 55.4 | element 4 |
| 9 | -7.396 | 0.925 | air |  |
| 10 | -5.493 | 0.7 | 1.762 / 26.5 | element 5 |
| 11 | 3.585 | 2.231 | 1.497 / 81.5 | element 6 |
| 12 | -9.915 | 0.15 | air |  |
| 13 | 6.075 | 2.306 | 1.495 / 81 | element 7, asphere |
| 14 | -14.117 | 0.502 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 2.173 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.5631E-03 | 2.8145E-05 | 5.8945E-07 | 0 | 0 | 0 |
| 4 | -0.8015 | -2.1755E-03 | -1.8533E-04 | 6.6918E-06 | 0 | 0 | 0 |
| 13 | -1.7398 | 2.7408E-04 | -5.5668E-05 | -6.6867E-07 | -1.1378E-07 | -2.7097E-09 | 4.8407E-10 |
| 14 | 0 | 2.9458E-03 | -1.2089E-04 | -6.1697E-06 | 5.3667E-08 | 1.5205E-09 | 1.8162E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7076 | mm | 0.0108 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
