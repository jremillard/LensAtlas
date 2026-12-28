# Wide-angle lens, 4 elements, 0.63 mm, f/2.96

- lens: US10488635B2/example-3
- source: US10488635B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.63
- f_number: 2.96
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 4 elements
and 4 aspheric surfaces. The focal length is 0.63 mm at f/2.96, with a half field of 105 degrees.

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
- Half field: 105.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -1.426, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.805 | 1.33 | air |  |
| 3 | 2.059 | 2.06 | 1.61441 / 25.11 | element 2, asphere |
| 4 | 15.195 | 0.51 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 0.894 | 0.3 | 1.68948 / 31.02 | element 3, asphere |
| 7 | 0.65 | 0.8 | 1.59201 / 67.02 | element 4 |
| 8 | -0.675 | 0.05 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.56977E-02 | -2.42074E-02 | -1.25273E-03 |
| 4 | 0 | -1.6089E-01 | 6.00386E-02 | 0 |
| 6 | 0 | -1.76167E-01 | 7.56171E-02 | 0 |
| 8 | 0 | 2.0145E+00 | -7.30124E+00 | 1.5149E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.63 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 0.73 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, curved image surface.
