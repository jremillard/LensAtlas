# Miniature camera lens, 8 elements, 9.96 mm, f/1.8242

- lens: US12504607B2/table-1
- source: US12504607B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.96
- f_number: 1.8242
- half_field_deg: 38.51
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 8 elements and 16 aspheric surfaces. The focal length is 9.96 mm at f/1.82, with a
half field of 38.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5123 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7276 | 0.4951 | 1.546 / 56 | element 1, asphere |
| 2 | 3.9638 | 0.1873 | air | asphere |
| 3 | 3.7251 | 1.231 | 1.546 / 56 | element 2, asphere |
| 4 | 21.5319 | 0.171 | air | asphere |
| 5 | 15.5401 | 0.28 | 1.667 / 20.4 | element 3, asphere |
| 6 | 6.5463 | 0.3193 | air | asphere |
| 7 | 13.3616 | 0.5352 | 1.546 / 56 | element 4, asphere |
| 8 | 31.9754 | 0.7601 | air | asphere |
| 9 | -16.3802 | 0.7091 | 1.677 / 19.2 | element 5, asphere |
| 10 | -111.214 | 0.5833 | air | asphere |
| 11 | -33.1684 | 0.6897 | 1.644 / 23.5 | element 6, asphere |
| 12 | -24.714 | 0.6957 | air | asphere |
| 13 | 5.2876 | 1.0095 | 1.57 / 37.4 | element 7, asphere |
| 14 | 21.5263 | 0.6062 | air | asphere |
| 15 | 5.1319 | 0.4187 | 1.537 / 55.7 | element 8, asphere |
| 16 | 2.3122 | 1.8836 | air | asphere |
| 17 | infinity | 0.23 | 1.518 / 64.2 |  |
| 18 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.26 | 4.67E-03 | -8.16E-04 | 5.57E-04 | -5.05E-04 | 3.32E-04 | -1.62E-04 | 5.76E-05 |
| 2 | -8.1 | 5.36E-03 | -3.32E-03 | 1.97E-03 | -1.25E-03 | 7.11E-04 | -3.26E-04 | 1.15E-04 |
| 3 | -3.89 | 1.28E-03 | -1.03E-03 | 1.62E-03 | -1.82E-03 | 1.54E-03 | -9.28E-04 | 4E-04 |
| 4 | -55.6 | -5.97E-03 | 9E-04 | -3.44E-04 | 7.93E-04 | -8.82E-04 | 5.9E-04 | -2.65E-04 |
| 5 | 17 | -6.01E-03 | 2.2E-03 | -2.11E-04 | 1.52E-04 | -9.51E-05 | -9.96E-05 | 1.6E-04 |
| 6 | 6.02 | -3.66E-03 | 5.55E-04 | 7.88E-04 | -1.42E-03 | 1.54E-03 | -1.26E-03 | 7.5E-04 |
| 7 | -19.3 | -1.81E-03 | 8.99E-04 | -4.16E-03 | 7.88E-03 | -9.49E-03 | 7.93E-03 | -4.72E-03 |
| 8 | 61 | -3.64E-03 | 2.07E-05 | -8.25E-05 | -2.6E-04 | 7.01E-04 | -6.76E-04 | 3.67E-04 |
| 9 | -24.6 | -1.37E-02 | 1.87E-04 | -2.83E-04 | -7.98E-04 | 1.86E-03 | -2.07E-03 | 1.48E-03 |
| 10 | -96 | -1.13E-02 | -1.53E-03 | 4.14E-03 | -5.67E-03 | 4.93E-03 | -3E-03 | 1.33E-03 |
| 11 | 15.4 | -1.33E-02 | 5.75E-04 | 2.03E-03 | -1.75E-03 | 7.91E-04 | -2.52E-04 | 6.19E-05 |
| 12 | -80.4 | -2.21E-02 | 8.76E-04 | 2.18E-03 | -1.2E-03 | 3.44E-04 | -5.68E-05 | 2.85E-06 |
| 13 | -11.2 | 5.26E-03 | -7.82E-03 | 2.59E-03 | -5.9E-04 | 1.01E-04 | -1.34E-05 | 1.36E-06 |
| 14 | -89.7 | 2.21E-02 | -9.36E-03 | 1.54E-03 | 1.16E-05 | -6.68E-05 | 1.7E-05 | -2.48E-06 |
| 15 | -40.3 | -3.83E-02 | 9.04E-03 | -2.11E-03 | 4.34E-04 | -6.49E-05 | 6.77E-06 | -4.97E-07 |
| 16 | -7.81 | -3.04E-02 | 7.05E-03 | -1.42E-03 | 2.37E-04 | -3.04E-05 | 2.91E-06 | -2.05E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.49E-05 | 2.8E-06 |
| 2 | -3.05E-05 | 5.99E-06 |
| 3 | -1.24E-04 | 2.77E-05 |
| 4 | 8.38E-05 | -1.88E-05 |
| 5 | -9.93E-05 | 3.63E-05 |
| 6 | -3.14E-04 | 9.16E-05 |
| 7 | 2.03E-03 | -6.34E-04 |
| 8 | -1.16E-04 | 1.74E-05 |
| 9 | -7.24E-04 | 2.48E-04 |
| 10 | -4.3E-04 | 1.02E-04 |
| 11 | -1.24E-05 | 2.16E-06 |
| 12 | 9.81E-07 | -2.6E-07 |
| 13 | -9.9E-08 | 4.76E-09 |
| 14 | 2.41E-07 | -1.64E-08 |
| 15 | 2.61E-08 | -9.83E-10 |
| 16 | 1.05E-08 | -3.88E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.96 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 65.8743 | mm | 0.527 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.0564 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.1843 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.632 | mm | 0.333 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.4628 | mm | 0.228 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 145.8869 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.0278 | mm | 0.0962 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.2712 | mm | 0.0662 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.4836 | mm | 0.00993 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5123 deg | 8.166 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
- Index: the patent does not say for which light it is. 4 of the 7 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
