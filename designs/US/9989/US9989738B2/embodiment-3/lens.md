# Wide-angle lens, 7 elements, 3.933 mm, f/1.2

- lens: US9989738B2/embodiment-3
- source: US9989738B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.933
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 3.933 mm at f/1.2,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0012 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.72542112 | 3.248 | 1.538 / 74.7 | element 1 |
| 2 | 11.09386061 | 7.792 | air |  |
| 3 | -36.41795267 | 2.608 | 1.497 / 81.61 | element 2 |
| 4 | 8.152586549 | 4.084 | air |  |
| 5 | 39.08120777 | 20.666 | 1.565 / 54.5 | element 3, asphere |
| 6 | -12.49157985 | -1.085 | air | asphere |
| 7 | infinity | 1.135 | air | stop |
| 8 | 9.881138916 | 5.984 | 1.497 / 81.61 | element 4 |
| 9 | -22.22607853 | 1.892 | air |  |
| 10 | -40.39950104 | 1.167 | 1.65 / 21.4 | element 5, asphere |
| 11 | 7.438588845 | 2.031 | air | asphere |
| 12 | 7.403619782 | 6.812 | 1.565 / 58 | element 6, asphere |
| 13 | -5.358437812 | 0.05 | air | asphere |
| 14 | 11.32410894 | 1.429 | 1.65 / 21.4 | element 7, asphere |
| 15 | 4.618366579 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 23.44729 | -2.429652E-06 | 5.570891E-07 | -8.455942E-09 | 2.438559E-10 |
| 6 | -2.811012 | -3.151645E-05 | 3.523769E-07 | -8.996938E-09 | 2.326271E-10 |
| 10 | 35.08533 | -1.667514E-04 | -1.080818E-05 | 1.91637E-07 | -5.605934E-10 |
| 11 | -0.6554327 | -6.451405E-04 | 3.180283E-06 | -1.505505E-07 | 2.233307E-09 |
| 12 | -3.142623 | 3.380216E-04 | -3.198528E-06 | 9.756499E-08 | -8.896257E-10 |
| 13 | -5.347068 | -4.612147E-05 | 5.027654E-07 | 2.120209E-07 | -4.012372E-09 |
| 14 | -37.52623 | -9.003988E-04 | -1.791377E-05 | 1.012513E-06 | -3.585733E-08 |
| 15 | -5.927011 | -1.610314E-03 | -8.335252E-06 | 1.747801E-07 | -2.045902E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9325 | mm | 0.0157 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.414 | mm | 0.235 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.118 | mm | 0.105 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.529 | mm | 0.156 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.639 | mm | 0.117 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.493 | mm | 0.0759 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.797 | mm | 0.0544 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -12.995 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -9.57251): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
