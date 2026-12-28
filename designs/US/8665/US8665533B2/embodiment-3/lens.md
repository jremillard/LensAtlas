# Camera lens, 5 elements, 6.56 mm, f/3.4

- lens: US8665533B2/embodiment-3
- source: US8665533B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.56
- f_number: 3.4
- half_field_deg: 31.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and optical imaging device
including the same". It has 5 elements and 6 aspheric surfaces. The focal length is 6.56 mm at
f/3.4, with a half field of 31.65 degrees.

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
- Half field: 31.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -753.587 | 0.5 | 1.513 / 70.7 | element 1 |
| 2 | 5.39 | 1.749 | air |  |
| 3 | 9.64 | 1.713 | 1.821 / 24.1 | element 2, asphere |
| 4 | 13.934 | 11.943 | air | asphere |
| 5 | infinity | 0 | air | stop in the patent, stop |
| 6 | 3.903 | 1.573 | 1.755 / 40.4 | element 3, asphere |
| 7 | -28.822 | 0.2 | air | asphere |
| 8 | 10.671 | 0.65 | 1.821 / 24.1 | element 4, asphere |
| 9 | 3.256 | 5.433 | air | asphere |
| 10 | 45.168 | 1.615 | 2.001 / 25.5 | element 5 |
| 11 | -39.733 | 2.952 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.690659 | 2.135757E-05 | -2.301943E-05 | 7.822465E-07 | -4.538396E-09 |
| 4 | -2.126241 | -2.786926E-04 | -3.334764E-05 | 1.427914E-06 | -2.839117E-08 |
| 6 | -0.705166 | 1.467241E-03 | 7.605664E-05 | -1.743266E-06 | 0 |
| 7 | -10.826915 | 8.508508E-05 | -3.353116E-05 | 5.105271E-07 | 0 |
| 8 | -0.545442 | -6.052017E-03 | 3.109667E-04 | 0 | 0 |
| 9 | -1 | -3.853703E-04 | 7.154881E-04 | 9.064496E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.56 | mm | 0.0262 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
