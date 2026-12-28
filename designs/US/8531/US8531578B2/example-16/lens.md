# Wide-angle lens, 4 elements, 0.88 mm, f/2.78

- lens: US8531578B2/example-16
- source: US8531578B2
- example: Example 16, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.88
- f_number: 2.78
- half_field_deg: 104.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.88 mm at f/2.78, with a half field of 104.05 degrees.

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
- Half field: 104.051 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.951 | 1.4 | 1.8042 / 46.49 | element 1 |
| 2 | 4.018 | 3.116 | air |  |
| 3 | 15.445 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.996 | 1.356 | air | asphere |
| 5 | 1.856 | 1.801 | 1.6028 / 28.3 | element 3, asphere |
| 6 | -4.704 | 0.537 | air | asphere |
| 7 | infinity | 0.758 | air | stop |
| 8 | 3.403 | 1.51 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.756 | 0.5 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -29.172 | -2.8984E-03 | -1.9962E-04 | 1.2592E-05 | 9.2223E-07 | -5.2269E-08 |
| 4 | -2 | 1.6709E-01 | -8.9139E-02 | 2.0888E-02 | -1.5288E-03 | -8.6482E-05 |
| 5 | 0 | 8.1748E-04 | -2.3735E-02 | 5.8736E-03 | 9.5558E-04 | -6.1595E-04 |
| 6 | 0 | 1.9053E-02 | 6.2215E-03 | -8.4784E-03 | 1.5257E-03 | 1.8851E-04 |
| 8 | 0 | -6.9402E-02 | 7.8209E-02 | -6.7923E-02 | 2.7912E-02 | -4.4255E-03 |
| 9 | -2 | -1.9873E-02 | 2.9005E-02 | -1.7074E-03 | -4.7814E-03 | 1.1174E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.88 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.362 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Image height 2.068 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
