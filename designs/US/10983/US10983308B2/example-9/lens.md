# Wide-angle lens, 5 elements, 0.98 mm, f/2.03

- lens: US10983308B2/example-9
- source: US10983308B2
- example: Numerical Example 9, TABLE-US-00033 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2.03
- half_field_deg: 106.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
lens system and camera". It has 5 elements and 5 aspheric surfaces. The focal length is 0.98 mm at
f/2.03, with a half field of 106.81 degrees.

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
- Half field: 106.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8744 | 0.9 | 1.8042 / 46.5 | element 1 |
| 2 | 3.1241 | 2.345 | air |  |
| 3 | 47.3453 | 0.8 | 1.80139 / 45.5 | element 2, asphere |
| 4 | 1.6767 | 1.435 | air | asphere |
| 5 | 10.6196 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | -3.9204 | -0.075 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 2.8701 | 0.95 | 1.82115 / 24.1 | element 4, asphere |
| 9 | 0.8661 | 2.2 | 1.61881 / 63.9 | element 5, asphere |
| 10 | -2.1039 | 1.6553 | air | asphere |
| 11 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.32906E-03 | -2.45416E-04 | -4.29022E-06 | 0 | 0 |
| 4 | -0.522888 | 3.8515E-04 | 6.91005E-03 | -1.27818E-03 | 0 | 0 |
| 8 | -0.912636 | -9.63603E-03 | -3.4671E-03 | 2.84322E-03 | -7.5278E-04 | 0 |
| 9 | -1.10765 | 5.5388E-02 | -5.19066E-02 | 1.98904E-02 | -1.15014E-03 | -1.09944E-03 |
| 10 | -0.934603 | 9.91918E-04 | 8.34182E-03 | -4.55425E-03 | 1.14295E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.25 | mm | 0.009 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Image height 1.9035 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
