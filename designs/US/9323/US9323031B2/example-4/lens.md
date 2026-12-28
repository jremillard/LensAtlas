# Wide-angle lens, 7 elements, 2.14 mm, f/2.3

- lens: US9323031B2/example-4
- source: US9323031B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.3
- half_field_deg: 53.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.14 mm at f/2.3, with a half field of
53.9 degrees.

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
- Half field: 53.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4144 | 1 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 3.1692 | 1.42 | air | asphere |
| 3 | 15.0866 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.7907 | 1.98 | air |  |
| 5 | 12.3356 | 1.72 | 1.95906 / 17.47 | element 3 |
| 6 | -12.3356 | 0.1 | air |  |
| 7 | 4.5066 | 0.8 | 1.95906 / 17.47 | element 4 |
| 8 | 2.341 | 0.24 | air |  |
| 9 | 2.9972 | 3.34 | 1.48749 / 70.23 | element 5 |
| 10 | -2.9972 | 0.1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 5.0625 | 2.11 | 1.48749 / 70.23 | element 6 |
| 13 | -5.0625 | 0.18 | air |  |
| 14 | -3.155 | 1.1 | 1.95906 / 17.47 | element 7 |
| 15 | -5.6031 | 0.5 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.313101E-03 | -2.11715E-05 | -1.352443E-06 | 5.112565E-08 |
| 2 | 0 | 7.399371E-04 | 7.609162E-06 | 3.678594E-05 | -8.002525E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
