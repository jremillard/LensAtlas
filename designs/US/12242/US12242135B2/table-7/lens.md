# Camera lens, 6 elements, 10.457 mm, f/1.6188

- lens: US12242135B2/table-7
- source: US12242135B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.457
- f_number: 1.6188
- half_field_deg: 29.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 10.457 mm at f/1.62, with a half field of
29.23 degrees.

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
- Half field: 29.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.506 | 1 | 1.777 / 49.6 | element 1 |
| 2 | 17.566 | 2.455 | air |  |
| 3 | -7.097 | 2.599 | 1.748 / 44.9 | element 2, asphere |
| 4 | -7.661 | 2.36 | air | asphere |
| 5 | infinity | 0.959 | air | stop |
| 6 | 26.611 | 2.865 | 1.725 / 50.5 | element 3 |
| 7 | -13.63 | 0.13 | air |  |
| 8 | 13 | 4.095 | 1.701 / 55 | element 4 |
| 9 | -15.026 | 0.5 | 1.779 / 24.7 | element 5 |
| 10 | 10.45 | 1.845 | air |  |
| 11 | -17.178 | 2.364 | 1.758 / 52.4 | element 6, asphere |
| 12 | -11.803 | 2.722 | air | asphere |
| 13 | infinity | 0.4 | 1.519 / 64.2 |  |
| 14 | infinity | 0.55 | air |  |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 5.256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.00783667 | -2.90564E-04 | 2.16128E-05 | 2.54554E-07 | -1.10355E-08 |
| 4 | -0.130191 | 2.3595E-04 | 8.82309E-06 | 1.65942E-07 | -5.04862E-09 |
| 11 | 7.89275 | 9.08003E-04 | 9.36894E-06 | -4.42549E-08 | -2.56948E-09 |
| 12 | 2.96276 | 9.33734E-04 | 1.23129E-05 | 1.69766E-07 | 7.21125E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.4572 | mm | 0.0418 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.1688 | mm | 0.145 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 132.3524 | mm | 1.06 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.8088 | mm | 0.102 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.5756 | mm | 0.0846 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.8469 | mm | 0.0628 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 41.8441 | mm | 0.335 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.235 deg | 5.145 | mm | 0.103 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 5.34099): the printed height may be that of the image sensor,
  or a rounded field angle.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- Index: the patent calls the index Nd, but 4 of the 7 materials are known glasses or plastics that
  have this index at 550 nm, and none fits the d line. For example, 1.519 is the glass or plastic
  with 1.51680 at the d line. So the line named in the patent is probably wrong. It is kept here as
  printed.
