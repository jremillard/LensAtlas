# Camera lens, 4 elements, 3.39 mm, f/2

- lens: US10983308B2/example-1
- source: US10983308B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2
- half_field_deg: 36.52
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 3 aspheric surfaces. The focal length is 3.39 mm at f/2,
with a half field of 36.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.8595 | 1.25 | 1.6779 / 55.5 | element 1 |
| 2 | 2.9826 | 6.05 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 3.8074 | 2.2 | 1.59282 / 68.7 | element 2 |
| 5 | -13.9388 | 0.1 | air |  |
| 6 | 4.9105 | 2.4 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -3.6033 | 0.6 | 1.82115 / 24.1 | element 4, asphere |
| 8 | 14.5391 | 3.3558 | air | asphere |
| 9 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1.75927 | -1.52095E-03 | 1.79405E-04 | -2.78274E-04 | 4.2634E-05 | -4.20364E-06 |
| 7 | -0.384102 | 3.30925E-02 | -1.52283E-02 | 5.35031E-03 | -1.10531E-03 | 8.11179E-05 |
| 8 | 11.5789 | 2.01859E-02 | -5.08517E-03 | 1.79353E-03 | -3.23303E-04 | 1.37551E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.52 deg | 2.2406 | mm | 0.0448 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
