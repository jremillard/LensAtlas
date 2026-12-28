# Wide-angle lens, 5 elements, 2.82 mm, f/2.8

- lens: US9435985B2/embodiment-2
- source: US9435985B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.8
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.82 mm at f/2.8, with a half field of 45.2 degrees.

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
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.857 | 0.42 | 1.535 / 55.7 | element 1, asphere |
| 2 | 6.363 | 0.626 | air | asphere |
| 3 | infinity | 0.084 | air | stop |
| 4 | -82.095 | 0.467 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.699 | 0.355 | air | asphere |
| 6 | -1.648 | 0.269 | 1.639 / 23.5 | element 3, asphere |
| 7 | -21.165 | 0.05 | air | asphere |
| 8 | -6.605 | 1.075 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.867 | 0.213 | air | asphere |
| 10 | 1.871 | 0.5 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.772 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5326 | 7.2831E-02 | -2.165E-02 | -9.3211E-03 | 5.2944E-02 | -3.2865E-02 | 7.1986E-03 | 0 |
| 2 | -90 | 2.127E-01 | -4.4583E-01 | 8.5458E-01 | -7.8691E-01 | 3.6466E-01 | -6.9581E-02 | 0 |
| 4 | -90 | -1.9542E-01 | -1.7465E-01 | -1.1833E+00 | 8.9591E-01 | -7.1247E+00 | 0 | 0 |
| 5 | 3.7832 | -2.7976E-01 | 3.2104E-01 | -1.9896E+00 | 4.4961E+00 | -4.8137E+00 | 0 | 0 |
| 6 | -1.6899 | -6.4526E-01 | 2.389E-01 | 9.1167E-02 | 2.4908E-01 | -2.9487E-02 | 0 | 0 |
| 7 | 70.055 | -2.9114E-01 | 2.9781E-02 | 3.2705E-01 | -3.2541E-01 | 9.6329E-02 | 0 | 0 |
| 8 | 29.276 | 8.3313E-02 | -4.6454E-01 | 9.3347E-01 | -1.0426E+00 | 7.2649E-01 | -2.9637E-01 | 5.4594E-02 |
| 9 | -1.9108 | -7.5339E-02 | 4.8902E-02 | -3.4302E-02 | 3.0356E-03 | 1.7424E-02 | -5.6647E-03 | 0 |
| 10 | -17.673 | -1.2019E-02 | -5.0298E-02 | 3.6637E-02 | -1.2367E-02 | 2.3184E-03 | -2.3035E-04 | 9.4367E-06 |
| 11 | -3.4643 | -6.644E-02 | 2.1197E-02 | -5.9305E-03 | 1.1258E-03 | -1.2741E-04 | 7.8029E-06 | -2.0127E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.3 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
