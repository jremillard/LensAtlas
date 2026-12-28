# Wide-angle lens, 6 elements, 3.361 mm, f/2

- lens: US9588320B1/embodiment-6
- source: US9588320B1
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.361
- f_number: 2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 3.361 mm at f/2,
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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.44003587 | 0.804 | 1.639 / 44.87 | element 1 |
| 2 | 4.254861863 | 1.908 | air |  |
| 3 | 7.545155267 | 0.593 | 1.565 / 58 | element 2, asphere |
| 4 | 2.844907775 | 1.438 | air | asphere |
| 5 | 9.452773017 | 6.341 | 2.003 / 19.32 | element 3 |
| 6 | 7.944762107 | 0.72 | air |  |
| 7 | infinity | 0.166 | air | stop |
| 8 | 9.423215068 | 1.693 | 1.565 / 58 | element 4, asphere |
| 9 | -5.458243499 | 1.313 | air | asphere |
| 10 | 5.485715271 | 3.292 | 1.565 / 58 | element 5, asphere |
| 11 | -9.021683561 | 0.467 | air | asphere |
| 12 | -6.368176615 | 1.243 | 1.65 / 21.4 | element 6, asphere |
| 13 | -16.28351201 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 3.172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.79465 | -4.528088E-04 | -5.915167E-05 | -1.949259E-06 | 7.900999E-08 |
| 4 | -0.440478 | -8.154164E-04 | -1.385958E-04 | -1.259808E-05 | -2.641008E-07 |
| 8 | -2.400412 | 1.65131E-04 | 7.65864E-06 | -3.691581E-05 | 2.661256E-06 |
| 9 | 0.260724 | -3.954209E-04 | -2.538394E-05 | -4.681239E-07 | -1.286066E-06 |
| 10 | -0.4565427 | -2.752755E-04 | 1.079948E-06 | -1.198336E-07 | -1.261169E-07 |
| 11 | 1.157969 | -6.203715E-04 | -5.138398E-05 | 2.109533E-06 | 5.216046E-08 |
| 12 | -0.07027494 | 1.587615E-05 | -2.99484E-05 | -2.669175E-06 | 3.710368E-07 |
| 13 | -50 | 1.650655E-03 | 1.048286E-04 | -2.594832E-06 | -1.231386E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.361 | mm | 0.0134 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.424 | mm | 0.0674 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.443 | mm | 0.0675 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.141 | mm | 0.353 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.557 | mm | 0.0525 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.789 | mm | 0.134 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.0 deg | 4 | mm | 0.08 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element3` (calculated 44.9099), `f_element6` (calculated -16.9253): element
  focal length computed at the 555 nm reference wavelength while the listed index/Abbe are d-line
  values; high-dispersion element differs by 1-2%.
