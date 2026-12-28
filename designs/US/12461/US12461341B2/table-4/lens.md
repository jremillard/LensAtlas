# Wide-angle lens, 8 elements, 6.236 mm, f/1.64

- lens: US12461341B2/table-4
- source: US12461341B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.236
- f_number: 1.64
- half_field_deg: 50.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.236 mm at f/1.64, with a half field
of 50.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.835 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.871 | 0.7 | 1.6 / 67 | element 1 |
| 2 | 4.429 | 1.652 | air |  |
| 3 | 32.546 | 2.853 | 2 / 16.5 | element 2 |
| 4 | 203.644 | 0.788 | air |  |
| 5 | infinity | 1.734 | air | stop |
| 6 | 20.801 | 2.379 | 1.6 / 65 | element 3, asphere |
| 7 | -9.236 | 0.057 | air | asphere |
| 8 | 72.087 | 2.544 | 1.5 / 90 | element 4 |
| 9 | -9.148 | 0.057 | air |  |
| 10 | -11.478 | 0.471 | 1.8 / 30 | element 5 |
| 11 | 15 | 0.855 | air |  |
| 12 | 25 | 3.796 | 1.9 / 40 | element 6, asphere |
| 13 | -12.046 | 0.057 | air | asphere |
| 14 | 22.703 | 3.827 | 1.75 / 50 | element 7 |
| 15 | -14.34 | 0.057 | air |  |
| 16 | -22.607 | 2.601 | 1.8 / 25 | element 8 |
| 17 | 14.414 | 5.572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.48 | -4.31E-04 | -6.29E-06 | 9.89E-07 | -1.88E-08 |
| 7 | 0.273 | -2.33E-04 | -4.96E-06 | 5.19E-07 | 4.72E-10 |
| 12 | -12.4 | -6.18E-05 | 4.16E-08 | 1.7E-07 | -2.06E-09 |
| 13 | -0.73 | 9.99E-05 | -9.26E-07 | 6.13E-08 | 5.65E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.236 | mm | 0.0249 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.084 | mm | 0.0567 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 38 | mm | 0.304 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.957 | mm | 0.0877 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.373 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.016 | mm | 0.0641 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.451 | mm | 0.0756 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.218 | mm | 0.0977 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -10.592 | mm | 0.0847 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated 38.4166): index of L22 is printed rounded (nd 2), too
  coarse; 38.42 vs 38.000.
