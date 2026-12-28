# Wide-angle lens, 6 elements, 4.075 mm, f/1.4

- lens: US9588320B1/embodiment-1
- source: US9588320B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.075
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.075 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.99625704 | 1.934 | 1.515 / 56.55 | element 1, asphere |
| 2 | 4.555209289 | 5.923 | air | asphere |
| 3 | infinity | 0.495 | air | stop |
| 4 | 5.333427366 | 2.486 | 1.544 / 55.96 | element 2, asphere |
| 5 | -6.781659971 | 0.502 | air | asphere |
| 6 | -5.697794287 | 0.38 | 1.642 / 22.46 | element 3, asphere |
| 7 | -8.883957518 | 0.401 | air | asphere |
| 8 | 13.19225664 | 1.236 | 1.544 / 55.96 | element 4, asphere |
| 9 | 21.55681832 | 0.025 | air | asphere |
| 10 | 8.987806345 | 1.072 | 1.515 / 56.55 | element 5, asphere |
| 11 | -3.158875374 | 0.025 | air | asphere |
| 12 | -29.46491425 | 1.031 | 1.642 / 22.46 | element 6, asphere |
| 13 | 3.593484273 | 2.412 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 43.10876 | 7.054243E-03 | -5.233264E-04 | 3.07789E-05 | -1.26065E-06 | 3.319093E-08 | -5.0516E-10 | 3.38E-12 |
| 2 | -4.707622 | 1.714312E-02 | -1.502232E-04 | -1.359611E-04 | 2.680747E-05 | -2.017491E-06 | 6.604615E-08 | -1.30163E-09 |
| 4 | 2.616025 | -8.377541E-03 | -1.838068E-03 | 1.233332E-03 | -2.390895E-03 | 1.998555E-03 | -9.734019E-04 | 2.478373E-04 |
| 5 | 2.445397 | -1.789549E-02 | -3.65752E-03 | -1.131622E-03 | 1.390351E-03 | -4.152857E-04 | 5.487286E-05 | -2.919339E-06 |
| 6 | 5.645686 | -3.379055E-03 | -1.225453E-03 | -5.979572E-03 | 4.556449E-03 | -1.177175E-03 | 1.370522E-04 | -5.974015E-06 |
| 7 | -21.17147 | -1.370959E-02 | 6.2502E-03 | -5.854426E-03 | 4.049451E-03 | -1.314592E-03 | 2.143097E-04 | -1.399894E-05 |
| 8 | -5.28722 | -2.937377E-02 | 2.743532E-03 | -2.457574E-03 | 1.874319E-03 | -6.013661E-04 | 8.79248E-05 | -4.770527E-06 |
| 9 | 62 | -1.359965E-01 | 6.628518E-02 | -2.129167E-02 | 4.396344E-03 | -5.542899E-04 | 3.768879E-05 | -1.052467E-06 |
| 10 | -21.14008 | -1.263831E-01 | 6.965399E-02 | -2.116027E-02 | 3.819371E-03 | -4.042083E-04 | 2.280473E-05 | -5.165452E-07 |
| 11 | -7.699904 | -1.927804E-02 | 2.478376E-03 | 1.438785E-03 | -7.013749E-04 | 1.253214E-04 | -9.943196E-06 | 2.898397E-07 |
| 12 | -61.55476 | -2.492467E-02 | -1.83536E-03 | 3.201343E-03 | -8.990757E-04 | 1.245343E-04 | -8.788363E-06 | 2.494302E-07 |
| 13 | -0.3120467 | -3.521844E-02 | 5.629654E-03 | -5.466925E-04 | 2.231154E-05 | 5.54899E-07 | -9.39692E-08 | 2.27836E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.075 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.828 | mm | 0.0626 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.897 | mm | 0.0472 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.738 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 59.205 | mm | 0.474 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.668 | mm | 0.0373 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.886 | mm | 0.0391 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 5 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element3` (calculated -25.9567), `f_element6` (calculated -4.92879):
  element focal length computed at the 555 nm reference wavelength while the listed index/Abbe are
  d-line values; high-dispersion element differs by 1-2%.
- **Doubtful value** `ih` (calculated 4.72457): the printed height may be that of the image sensor,
  or a rounded field angle.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
