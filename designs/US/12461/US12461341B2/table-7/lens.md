# Wide-angle lens, 8 elements, 6.232 mm, f/1.64

- lens: US12461341B2/table-7
- source: US12461341B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.232
- f_number: 1.64
- half_field_deg: 50.86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.232 mm at f/1.64, with a half field
of 50.86 degrees.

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
- Half field: 50.8625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -402.26 | 0.7 | 1.6 / 70 | element 1 |
| 2 | 4.549 | 1.694 | air |  |
| 3 | 44.926 | 1.186 | 2 / 17 | element 2 |
| 4 | -398.15 | 1.497 | air |  |
| 5 | infinity | 2.601 | air | stop |
| 6 | 19.203 | 3.59 | 1.6 / 60 | element 3, asphere |
| 7 | -7.508 | 0.105 | air | asphere |
| 8 | -92.012 | 2.592 | 1.5 / 90 | element 4 |
| 9 | -11.13 | 0.098 | air |  |
| 10 | -13.981 | 0.498 | 1.8 / 25 | element 5 |
| 11 | 13.981 | 0.508 | air |  |
| 12 | 20.009 | 3.45 | 1.9 / 40 | element 6, asphere |
| 13 | -14.022 | 0.089 | air | asphere |
| 14 | 26.004 | 3.592 | 1.7 / 50 | element 7 |
| 15 | -14.409 | 0.063 | air |  |
| 16 | -18.43 | 2.474 | 1.7 / 30 | element 8 |
| 17 | 14.209 | 5.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3.3 | -3.98E-04 | 2.25E-06 | -8.19E-08 | 3.46E-10 |
| 7 | -0.373 | 1.61E-04 | -4.95E-06 | 1.43E-07 | -2.36E-09 |
| 12 | 0.171 | 1.8E-05 | -8.88E-07 | 1.85E-08 | -5.55E-12 |
| 13 | -0.577 | 9.89E-05 | -4.86E-08 | 1.47E-08 | -1.42E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.232 | mm | 0.0249 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.473 | mm | 0.0598 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 40.002 | mm | 0.32 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.446 | mm | 0.0756 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.005 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.607 | mm | 0.0689 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.58 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 13.699 | mm | 0.11 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -11.047 | mm | 0.0884 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.21 | mm | 0.0208 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated 40.4248): index of L32 is printed rounded (nd 2), too
  coarse; 40.42 vs 40.002.
