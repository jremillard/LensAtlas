# Wide-angle lens, 4 elements, 1.59 mm, f/1.92

- lens: US10295787B2/example-5
- source: US10295787B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 1.92
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 4 elements
and 3 aspheric surfaces. The focal length is 1.59 mm at f/1.92, with a half field of 105 degrees.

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
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -4.5, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17 | 0.6 | 1.72916 / 54.68 | element 1 |
| 2 | 4.314 | 4.28 | air |  |
| 3 | 100 | 3.37 | 1.61441 / 25.11 | element 2, asphere |
| 4 | -5.369 | 0.5 | air | asphere |
| 5 | infinity | 0.23 | air | stop |
| 6 | 3.823 | 1.6 | 1.80625 / 40.91 | element 3, asphere |
| 7 | -1.512 | 0.5 | 1.92286 / 18.9 | element 4 |
| 8 | -3.926 | 1.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.2056E-03 | -1.57519E-04 | 2.06857E-05 |
| 4 | 0 | 1.12963E-03 | 0 | 0 |
| 6 | 0 | -1.81291E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.8 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, curved image surface.
