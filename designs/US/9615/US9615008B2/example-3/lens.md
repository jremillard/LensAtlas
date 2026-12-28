# Wide-angle lens, 8 elements, 3.5 mm, f/2.44

- lens: US9615008B2/example-3
- source: US9615008B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.44
- half_field_deg: 58.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements and 2 aspheric surfaces. The focal length is 3.5 mm at
f/2.44, with a half field of 58.3 degrees.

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
- Half field: 58.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.518 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 3.199 | 1.2 | air |  |
| 3 | 3.5051 | 0.8 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 2.3364 | 1.8 | air | asphere |
| 5 | -28.7076 | 1.76 | 1.95906 / 17.47 | element 3 |
| 6 | -10.8755 | 0.1 | air |  |
| 7 | 5.618 | 0.8 | 1.95906 / 17.47 | element 4 |
| 8 | 3.7971 | 0.9 | air |  |
| 9 | 6.1128 | 2.2 | 1.618 / 63.33 | element 5 |
| 10 | -4.8719 | 1.51 | air |  |
| 11 | infinity | 1.1 | air | stop |
| 12 | -38.9068 | 1.3 | 1.6968 / 55.53 | element 6 |
| 13 | -5.8158 | 0.71 | air |  |
| 14 | -3.4 | 0.8 | 1.95906 / 17.47 | element 7 |
| 15 | -6.7284 | 0.1 | air |  |
| 16 | 24.538 | 1.2 | 1.7725 / 49.6 | element 8 |
| 17 | -11.7677 | 0.5 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 2.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.983412366 | 2.3342799E-03 | -3.4412273E-04 | 1.0593991E-05 | -3.9173272E-07 |
| 4 | -1.34470487 | 1.0344955E-02 | -6.5960619E-04 | 4.0737099E-06 | -2.6196174E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
