# Miniature camera lens, 6 elements, 2.921 mm

- lens: US9279958B2/example-4
- source: US9279958B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.921
- f_number: 2.49
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.921 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.35454 | 0.96131 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 5.50255 | 1.09209 | air | asphere |
| 3 | 4.69542 | 0.51366 | 1.63361 / 23.62 | element 2, asphere |
| 4 | 11.88936 | 1.13439 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 2.54917 | 0.98723 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -2.56138 | 0.25093 | air | asphere |
| 8 | -3.93083 | 0.48257 | 1.63361 / 23.62 | element 4, asphere |
| 9 | 4.5216 | 0.45662 | air | asphere |
| 10 | -7.77892 | 1.5518 | 1.54488 / 54.87 | element 5, asphere |
| 11 | -0.75734 | 0.10181 | air | asphere |
| 12 | -10.51498 | 0.62726 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 0.91034 | 0.63328 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.25474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1459058 | 8.0207508E-04 | 5.6026373E-02 | -7.2084578E-02 | 1.2077554E-01 | -1.4497679E-01 | 1.0277291E-01 | -4.3713502E-02 |
| 2 | -0.08717551 | 3.4146976E-02 | 1.8030773E-02 | -1.3791462E-01 | 6.1758461E-01 | -9.9541642E-01 | 7.705726E-01 | -2.6856525E-01 |
| 3 | -1.99994464 | -1.1134476E-02 | 1.7530644E-01 | -4.6716838E-01 | 1.5123395E+00 | -3.2740003E+00 | 4.3636825E+00 | -3.5722991E+00 |
| 4 | -1.65870058 | -1.7290724E-02 | 2.2157898E-01 | -5.8565737E-01 | 1.732086E+00 | -3.8722533E+00 | 5.890053E+00 | -5.8281174E+00 |
| 6 | 1.7437121 | -2.7179291E-03 | 1.1043048E-01 | -1.0324743E+00 | 6.3180784E+00 | -2.3544513E+01 | 5.5316108E+01 | -8.2821727E+01 |
| 7 | -6.4907334 | -8.7839452E-03 | 3.8551491E-01 | -5.15747E+00 | 2.9463587E+01 | -9.7848913E+01 | 2.0135991E+02 | -2.6112721E+02 |
| 8 | 4.897952 | 1.4021379E-02 | -1.6377736E-01 | -8.0226712E-01 | 5.6852088E+00 | -1.9390695E+01 | 3.8201692E+01 | -4.5661784E+01 |
| 9 | -2.0549799 | -1.3881423E-02 | -3.2567858E-02 | -3.8739349E-01 | 1.851188E+00 | -5.5290465E+00 | 1.0291932E+01 | -1.2000835E+01 |
| 10 | 0.7478891 | 1.2536356E-02 | -3.2144087E-03 | -1.3316388E-01 | 3.4238614E-01 | -3.0440304E-01 | -1.5150609E-01 | 3.6371443E-01 |
| 11 | -3.4196285 | 4.8875672E-02 | 1.9716303E-01 | -2.1991887E+00 | 7.1323843E+00 | -1.3981884E+01 | 1.7775835E+01 | -1.4621744E+01 |
| 12 | 3.8525922 | 1.4709891E-01 | -1.0135223E-01 | 2.6740513E-01 | -1.0442615E+00 | 1.5931959E+00 | -1.3820134E+00 | 7.5653008E-01 |
| 13 | -6.6243804 | 9.8260267E-02 | -1.8215512E-01 | 1.8223576E-01 | -3.4619561E-01 | 4.480925E-01 | -3.5540698E-01 | 1.7945885E-01 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.1059782E-02 | -1.5337514E-03 | 8.9553153E-05 |
| 2 | -8.3787747E-04 | 2.6770876E-02 | -5.2535697E-03 |
| 3 | 1.7305225E+00 | -4.5696147E-01 | 5.153855E-02 |
| 4 | 3.52287E+00 | -1.1818384E+00 | 1.7009325E-01 |
| 6 | 7.6588298E+01 | -3.9846726E+01 | 8.8962665E+00 |
| 7 | 2.0776243E+02 | -9.2662734E+01 | 1.7742904E+01 |
| 8 | 3.2359974E+01 | -1.2346533E+01 | 1.9519746E+00 |
| 9 | 8.630333E+00 | -3.5306416E+00 | 6.3467454E-01 |
| 10 | -1.8061772E-01 | 2.0716889E-02 | 3.2257002E-04 |
| 11 | 7.4916968E+00 | -2.1737092E+00 | 2.7311118E-01 |
| 12 | -2.5597362E-01 | 4.8420159E-02 | -3.8973488E-03 |
| 13 | -5.6684048E-02 | 1.0248363E-02 | -8.1024818E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.921 | mm | 0.0117 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.218 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
