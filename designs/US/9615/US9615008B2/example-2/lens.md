# Wide-angle lens, 8 elements, 3.51 mm, f/2.44

- lens: US9615008B2/example-2
- source: US9615008B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.44
- half_field_deg: 57.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements and 2 aspheric surfaces. The focal length is 3.51 mm at
f/2.44, with a half field of 57.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7657 | 0.8 | 1.6968 / 55.53 | element 1 |
| 2 | 3.83 | 1.2 | air |  |
| 3 | 10.8644 | 0.8 | 1.755 / 52.32 | element 2 |
| 4 | 3.3704 | 1.36 | air |  |
| 5 | -49.6642 | 1.92 | 1.92286 / 18.9 | element 3 |
| 6 | -7.7781 | 0.77 | air |  |
| 7 | -68.5705 | 0.8 | 1.92286 / 18.9 | element 4 |
| 8 | 8.6612 | 0.2 | air |  |
| 9 | 4.199 | 2.2 | 1.58913 / 61.15 | element 5, asphere |
| 10 | -4.3806 | 1.47 | air | asphere |
| 11 | infinity | 1.94 | air | stop |
| 12 | -48.5595 | 1.73 | 1.834 / 37.16 | element 6 |
| 13 | -6.0404 | 0.5 | air |  |
| 14 | -3.3719 | 0.8 | 1.92286 / 18.9 | element 7 |
| 15 | -7.9233 | 0.11 | air |  |
| 16 | 19.1003 | 1.8 | 1.741 / 52.64 | element 8 |
| 17 | -20.8674 | 0.5 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.303937 | 4.9138049E-04 | -3.5241245E-04 | 6.2619988E-05 | -7.1481101E-06 |
| 10 | -1.98426856 | -1.9279385E-03 | -4.0366994E-05 | 9.0237765E-06 | -2.516951E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
