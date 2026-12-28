# Miniature camera lens, 5 elements, 4.688 mm, f/1.4

- lens: US9823442B2/embodiment-2
- source: US9823442B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.688
- f_number: 1.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.688 mm at
f/1.4, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.303 | air | stop |
| 2 | 2.816969347 | 0.738 | 1.565 / 58 | element 1, asphere |
| 3 | 23.89117189 | 0.435 | air | asphere |
| 4 | -12.32714604 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 14.24238845 | 0.457 | air | asphere |
| 6 | 12.32710194 | 0.651 | 1.65 / 21.4 | element 3, asphere |
| 7 | 14.86484313 | 0.172 | air | asphere |
| 8 | -4.825384971 | 2.269 | 1.565 / 58 | element 4, asphere |
| 9 | -1.441501731 | 0.05 | air | asphere |
| 10 | 2.022492061 | 0.681 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.012476983 | 1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.3669418 | 7.805126E-03 | 2.015232E-03 | -1.037964E-04 | 4.549866E-04 | -1.892543E-04 | 5.011209E-05 |
| 3 | 47.53379 | 7.177354E-03 | 3.823555E-04 | 2.259642E-04 | -1.935786E-04 | 6.553195E-05 | 1.968792E-06 |
| 4 | -50 | -2.330407E-03 | 1.375999E-03 | -6.637006E-04 | 5.724182E-04 | -5.787333E-04 | 1.816366E-04 |
| 5 | 40.58347 | -2.117075E-02 | 4.973055E-03 | -8.232095E-04 | -1.096281E-03 | 4.049839E-04 | -1.899176E-05 |
| 6 | 20.13921 | -6.139002E-02 | -8.689832E-03 | -3.239466E-03 | 9.659867E-04 | -1.211179E-04 | -2.3621E-04 |
| 7 | 35.4171 | -5.631387E-03 | -6.92744E-03 | 1.300116E-03 | 1.109685E-04 | -1.567888E-04 | 2.445907E-05 |
| 8 | -23.94674 | 1.103233E-02 | 4.546929E-03 | -2.573737E-03 | -1.071445E-04 | 1.569467E-04 | -1.536062E-05 |
| 9 | -2.637194 | -1.437934E-02 | -1.694017E-03 | 4.304842E-04 | 1.401032E-05 | -2.500616E-05 | 3.437496E-06 |
| 10 | -7.050621 | -7.292331E-03 | -1.439686E-03 | 1.936612E-04 | -1.373793E-05 | 1.878265E-06 | -1.141699E-07 |
| 11 | -3.46316 | -1.376213E-02 | 1.097565E-03 | -1.249126E-04 | 2.199092E-06 | 7.633947E-07 | -4.116652E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6879 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.564 | mm | 0.0445 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.216 | mm | 0.0817 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.919 | mm | 0.0234 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.457 | mm | 0.0357 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 100.891): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values. The lens is very weak (100.00).
