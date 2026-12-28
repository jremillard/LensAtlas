# Wide-angle lens, 3 elements, 0.65 mm, f/3.03

- lens: US10488635B2/example-1
- source: US10488635B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.65
- f_number: 3.03
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 3 elements
and 4 aspheric surfaces. The focal length is 0.65 mm at f/3.03, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -1.419, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.727 | 1.13 | air |  |
| 3 | 2.028 | 2.21 | 1.61441 / 25.11 | element 2, asphere |
| 4 | -21.498 | 0.71 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 0.797 | 1.1 | 1.5255 / 55.2 | element 3, asphere |
| 7 | -0.656 | 0.05 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.2313E-02 | -1.91427E-02 | 1.4935E-03 |
| 4 | 0 | -6.38357E-02 | 1.53933E-02 | 0 |
| 6 | 0 | -4.1069E-01 | 5.39893E-01 | 0 |
| 7 | 0 | 2.18638E+00 | -7.75462E+00 | 1.82742E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.65 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 0.73 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, curved image surface.
