# Wide-angle lens, 3 elements, 1.59 mm, f/2.02

- lens: US10295787B2/example-1
- source: US10295787B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.02
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 3 elements
and 4 aspheric surfaces. The focal length is 1.59 mm at f/2.02, with a half field of 91 degrees.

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
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -6, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17 | 0.6 | 1.72916 / 54.68 | element 1 |
| 2 | 3.989 | 4.04 | air |  |
| 3 | -17.043 | 3.28 | 1.61441 / 25.11 | element 2, asphere |
| 4 | -4.777 | 2.08 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.147 | 1.48 | 1.5255 / 55.2 | element 3, asphere |
| 7 | -2.835 | 2.31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.27579E-03 | 1.02482E-04 | 0 |
| 4 | 0 | 2.03599E-03 | 0 | 0 |
| 6 | 0 | -1.79617E-02 | 0 | 0 |
| 7 | 0 | -2.695E-03 | 6.38861E-03 | -2.5189E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.81 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, curved image surface.
