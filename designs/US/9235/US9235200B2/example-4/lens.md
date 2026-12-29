# Miniature camera lens, 6 elements, 2.888 mm

- lens: US9235200B2/example-4
- source: US9235200B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.888
- f_number: 2.41
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.888 mm.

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
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.78497 | 0.275 | 1.63351 / 23.63 | element 1, asphere |
| 2 | 2.50107 | 0.22 | air | asphere |
| 3 | infinity | -0.02 | air | stop |
| 4 | 2.77972 | 0.458 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.62973 | 0.466 | air | asphere |
| 6 | -1.71139 | 0.275 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 58.41343 | 0.079 | air | asphere |
| 8 | -6.66998 | 0.32 | 1.54492 / 55.89 | element 4, asphere |
| 9 | 100.04106 | 0.07 | air | asphere |
| 10 | 4.02789 | 0.715 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -0.98834 | 0.07 | air | asphere |
| 12 | 1.69746 | 0.507 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.66004 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.0168903 | 7.0943423E-04 | -4.1362227E-02 | 2.2262497E-01 | -4.7588984E-01 | 1.9507864E-01 | 5.9045988E-01 | -9.0562026E-01 |
| 2 | -7.0562391 | 1.3083403E-02 | -4.0887366E-02 | 7.2266838E-01 | -9.6797873E-01 | -3.7128847E+00 | 1.517286E+01 | -2.0393657E+01 |
| 4 | -11.476225 | -3.9312849E-02 | 2.7709486E-01 | -6.4918688E-01 | 9.8077679E-01 | -5.6238018E-01 | -1.6567907E+00 | 3.6822159E+00 |
| 5 | -1.99449394 | 6.9908004E-04 | -1.8645421E-01 | 5.5978947E-04 | 9.6963286E-02 | -2.2314406E-01 | -6.9010726E-01 | 1.6565018E+00 |
| 6 | -6.8323205 | -5.087701E-02 | -7.2096239E-01 | 7.619752E-01 | -1.3844374E+00 | 5.4045932E-01 | 3.8110848E+00 | -5.9497554E+00 |
| 7 | 48.33484 | -1.0095959E-02 | -1.0444481E+00 | 1.8219311E+00 | -1.3816693E+00 | 5.5517088E-01 | -1.8059901E-01 | 2.1874382E-01 |
| 8 | 18.511756 | -1.0863742E-01 | -2.2058305E-01 | -3.5468442E-01 | 3.1371862E+00 | -3.9829934E+00 | 9.4351492E-01 | 1.1273319E+00 |
| 9 | 49.000024 | -2.375847E-01 | 1.1089749E-01 | -9.321686E-01 | 1.8604655E+00 | -8.4197002E-01 | -3.2136838E-01 | -3.4359909E-02 |
| 10 | -26.862713 | -1.0217054E-01 | -1.3596677E-01 | -5.1997229E-02 | 2.8123902E-01 | -8.9224255E-03 | -1.3843268E-01 | -5.4654004E-02 |
| 11 | -2.2608919 | -3.0055803E-01 | 7.7660357E-01 | -7.9012195E-01 | 1.6455294E-01 | 1.5891352E-01 | -8.3114808E-03 | -4.3187161E-02 |
| 12 | -3.9617889 | -2.6119534E-01 | 2.2377837E-02 | -7.0271033E-02 | 2.3020893E-01 | -1.7711406E-01 | 6.118583E-02 | -1.0051485E-02 |
| 13 | -3.6887776 | 2.798795E-02 | -3.5401624E-01 | 3.6596321E-01 | -1.3444145E-01 | -1.5560453E-02 | 2.7548718E-02 | -8.0011039E-03 |

| surface | A10 |
|---|---|
| 1 | 3.7700151E-01 |
| 2 | 9.9970287E+00 |
| 4 | -2.4953782E+00 |
| 5 | -1.117107E+00 |
| 6 | 2.7189931E+00 |
| 7 | -1.691527E-01 |
| 8 | -5.6593853E-01 |
| 9 | 2.0018952E-01 |
| 10 | 5.8617666E-02 |
| 11 | 7.3241576E-03 |
| 12 | 6.2475922E-04 |
| 13 | 7.7793132E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.888 | mm | 0.0116 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.18 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
