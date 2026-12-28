# Wide-angle lens, 7 elements, 3.067 mm, f/1.8

- lens: US9897781B2/embodiment-6
- source: US9897781B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.067
- f_number: 1.8
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 3.067 mm at
f/1.8, with a half field of 89.95 degrees.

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
- Half field: 89.9503 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.67095984 | 1.476 | 1.517 / 64.2 | element 1 |
| 2 | 8.183424912 | 5.043 | air |  |
| 3 | -51.59334152 | 1.806 | 1.543 / 56.5 | element 2, asphere |
| 4 | 4.3249064 | 1.93 | air | asphere |
| 5 | 8.728094302 | 14.069 | 1.565 / 54.5 | element 3, asphere |
| 6 | -8.405984377 | 0.124 | air | asphere |
| 7 | infinity | -0.074 | air | stop |
| 8 | 4.591668312 | 3.36 | 1.565 / 58 | element 4, asphere |
| 9 | -8.995706994 | 0.364 | air | asphere |
| 10 | -10.31325551 | 0.624 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.575584091 | 0.262 | air | asphere |
| 12 | 4.468024598 | 1.135 | 1.565 / 58 | element 6, asphere |
| 13 | 10.8142554 | 2.089 | air | asphere |
| 14 | 7.31101863 | 1.488 | 1.583 / 30.2 | element 7, asphere |
| 15 | 39.29898088 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 14.04596 | -1.480116E-06 | -4.364534E-07 | -2.071583E-09 | 8.776142E-11 | 3.819415E-12 | -4.291027E-14 |
| 4 | -0.4266236 | -1.616313E-04 | -6.156245E-06 | 4.192553E-07 | 4.290674E-09 | -3.273222E-10 | -2.864748E-19 |
| 5 | -0.1098075 | -2.443483E-04 | -1.132062E-06 | 2.188724E-07 | 2.576816E-09 | -1.061632E-10 | -3.304118E-18 |
| 6 | -3.038984 | -2.222242E-04 | 6.133174E-05 | -6.892997E-06 | 3.796767E-07 | -4.575342E-15 | -1.229511E-18 |
| 8 | -0.5265998 | 7.399341E-04 | 9.665711E-05 | -4.468368E-06 | 5.318192E-07 | -2.261712E-16 | 1.028701E-18 |
| 9 | -13.17393 | -1.341471E-03 | -7.715309E-05 | 5.783287E-05 | -5.009515E-06 | 2.848871E-17 | 8.708729E-19 |
| 10 | -0.7930974 | -4.3677E-03 | 2.506131E-04 | 4.220215E-05 | -7.545835E-06 | -1.251307E-16 | -9.712229E-20 |
| 11 | -5.651496 | 3.403175E-03 | 1.212717E-04 | -1.560631E-05 | 2.708137E-06 | 6.561279E-17 | 3.301993E-18 |
| 12 | -8.867701 | 2.537252E-03 | 2.641491E-04 | -2.388067E-05 | 2.180702E-07 | -2.757804E-16 | -2.076635E-18 |
| 13 | -42.21424 | 1.252886E-03 | 3.80273E-04 | 2.154311E-05 | -3.817824E-06 | 8.422195E-17 | -6.921182E-18 |
| 14 | -6.215108 | -9.810462E-04 | -8.489692E-06 | -1.0466E-06 | -4.076224E-08 | 1.600904E-11 | 2.192944E-19 |
| 15 | -50 | -1.258587E-03 | -2.773735E-05 | -6.303712E-07 | -3.411779E-08 | 3.933449E-11 | -3.46165E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0669 | mm | 0.0123 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.981 | mm | 0.152 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.243 | mm | 0.0579 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.746 | mm | 0.086 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.89 | mm | 0.0471 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.617 | mm | 0.101 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 15.056 | mm | 0.12 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.01369): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
