# Miniature camera lens, 3 elements, 3.25 mm, f/1.8

- lens: US10551617B2/example-3
- source: US10551617B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus which
corrects chromatic aberration in a wide wavelength range, and capsule endoscope". It has 3 elements
and 5 aspheric surfaces. The focal length is 3.25 mm at f/1.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -4.377, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.108 | 1.67 | 1.497 / 81.54 | element 1, asphere |
| 3 | -1.372 | 0.05 | air | asphere |
| 4 | -1.247 | 0.3 | 1.63387 / 23.38 | element 2, asphere |
| 5 | -1.147 | 0.5 | 1.68948 / 31.02 | element 3, asphere |
| 6 | -2.255 | 2.13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.183 | 4.82992E-03 | 7.27948E-03 | -1.01893E-02 |
| 3 | -1.251 | 9.05011E-02 | -6.32413E-02 | -9.77958E-03 |
| 4 | -0.174 | 1.50072E-01 | -2.2385E-02 | 3.63989E-03 |
| 5 | -5.311 | -1.10811E-01 | 8.05052E-02 | -1.12041E-01 |
| 6 | -2.916 | 1.66386E-02 | 3.46597E-03 | 2.78824E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: curved image surface.
