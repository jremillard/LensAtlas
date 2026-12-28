# Miniature camera lens, 7 elements, 5.68 mm, f/1.9

- lens: US9961244B2/embodiment-1
- source: US9961244B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 1.9
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.68 mm at f/1.9, with a half field of 28.3 degrees.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.181 | 1 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.252 | 3.238 | air | asphere |
| 3 | -5.92 | 3.159 | 1.614 / 25.6 | element 2, asphere |
| 4 | -7.284 | 0.1 | air | asphere |
| 5 | 4.626 | 2.82 | 1.544 / 55.9 | element 3, asphere |
| 6 | -13.179 | -0.167 | air | asphere |
| 7 | infinity | 1.602 | air | stop |
| 8 | 98.781 | 0.906 | 1.633 / 23.4 | element 4, asphere |
| 9 | 2.763 | 0.149 | air | asphere |
| 10 | 4.151 | 3.338 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.431 | 1.026 | air | asphere |
| 12 | 14.226 | 0.648 | 1.583 / 30.2 | element 6, asphere |
| 13 | 8.412 | 0.099 | air | asphere |
| 14 | 2.486 | 0.8 | 1.544 / 55.9 | element 7, asphere |
| 15 | 2.166 | 1 | air | asphere |
| 16 | infinity | 0.7 | 1.517 / 64.2 |  |
| 17 | infinity | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.1807 | -1.1925E-04 | 1.8817E-06 | -1.1255E-06 | 6.253E-08 | 0 | 0 |
| 2 | 0.34043 | -1.1956E-03 | -4.9516E-05 | -8.9391E-06 | 8.4241E-08 | 0 | 0 |
| 3 | 1.9882 | -2.4128E-04 | 2.5768E-05 | -2.0904E-06 | 1.8724E-06 | 0 | 0 |
| 4 | -0.389 | 9.008E-05 | 4.5084E-05 | 3.8405E-07 | 3.7898E-07 | 0 | 0 |
| 5 | -0.53114 | 3.252E-04 | -3.1269E-06 | 4.0507E-06 | -9.959E-07 | 0 | 0 |
| 6 | 3.5918 | -2.2266E-03 | 1.4038E-04 | -2.3596E-05 | 1.2905E-06 | 0 | 0 |
| 8 | -90 | -2.1035E-02 | 2.8761E-03 | -3.7269E-04 | 1.948E-05 | 0 | 0 |
| 9 | -4.1064 | -4.1968E-03 | 9.4233E-04 | 4.0039E-06 | -6.7336E-06 | 0 | 0 |
| 10 | -2.0075 | -2.0423E-03 | -1.2719E-04 | 1.5599E-04 | -1.482E-05 | 0 | 0 |
| 11 | -1.7158 | -4.4866E-03 | 4.6202E-04 | -4.1116E-05 | 1.7036E-06 | 0 | 0 |
| 12 | 25.106 | 8.2483E-03 | -8.8326E-03 | 1.7317E-03 | -2.5251E-04 | 2.2279E-05 | -8.4111E-07 |
| 13 | 6.5392 | 5.6805E-03 | -1.0348E-02 | 2.3252E-03 | -2.907E-04 | 2.0122E-05 | -6.0944E-07 |
| 14 | -2.3882 | -2.5717E-02 | 9.0312E-04 | 7.6099E-04 | -1.379E-04 | 9.98E-06 | -2.813E-07 |
| 15 | -0.87887 | -4.6985E-02 | 7.1837E-03 | -7.7392E-04 | 5.5476E-05 | -2.5375E-06 | 4.6489E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.68 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -431.21 | mm | 3.45 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -36.79 | mm | 0.294 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -265.92 | mm | 2.13 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element7` (calculated -259.561): very weak element; rounding of the printed
  3-decimal radii moves f7 by several units (table gives -259.6).
