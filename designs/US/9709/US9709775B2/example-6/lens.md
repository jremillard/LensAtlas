# Miniature camera lens, 6 elements, 3.038 mm, f/2.41

- lens: US9709775B2/example-6
- source: US9709775B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.038
- f_number: 2.41
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.038 mm at f/2.41, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.48353 | 0.481 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 5.8943 | 0.218 | air | asphere |
| 4 | 10.23199 | 0.262 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.30136 | 0.1 | air | asphere |
| 6 | 3.77092 | 0.394 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 37.33223 | 0.233 | air | asphere |
| 8 | -11.32172 | 0.4 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.97946 | 0.102 | air | asphere |
| 10 | -1.79154 | 0.325 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -1.91796 | 0.102 | air | asphere |
| 12 | 3.25074 | 0.325 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.72407 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.62872607 | -4.6920696E-02 | 3.4599541E-01 | -9.1824076E-01 | 1.7545129E+00 | -2.7699361E+00 | 3.9521041E+00 | -3.7119024E+00 |
| 3 | 5.8677188 | 2.0709156E-02 | -3.70487E-01 | 1.0966423E+00 | -2.4567067E+00 | 1.838272E+00 | 9.1757492E-01 | -2.4939143E+00 |
| 4 | -7.0446027 | 1.9944048E-02 | -5.7401837E-01 | 9.3805935E-01 | -3.30734E+00 | 6.2242496E+00 | -5.8987134E+00 | 6.556757E-01 |
| 5 | -43.792682 | 3.5906033E-02 | -1.2908121E-01 | 1.4400769E+00 | -6.5085333E+00 | 1.2558552E+01 | -1.2587419E+01 | 6.0095317E+00 |
| 6 | -15.887156 | -5.6912036E-02 | 4.3448989E-01 | -1.6065038E+00 | 2.4658366E+00 | -1.7982555E-01 | -3.6326699E+00 | 3.8026544E+00 |
| 7 | -50.956685 | -1.659977E-01 | 1.248073E+00 | -6.6097493E+00 | 1.8907704E+01 | -3.3178733E+01 | 3.475807E+01 | -1.992858E+01 |
| 8 | 10.629115 | 2.2348265E-02 | -3.3317302E-01 | 5.7688577E-01 | -3.5828067E-01 | 1.8918943E-02 | -5.7216065E-02 | 2.5814616E-03 |
| 9 | -3.4290088 | -7.0139107E-02 | 7.2410019E-02 | -4.2539543E-01 | 2.1604707E+00 | -4.0352538E+00 | 4.1215138E+00 | -2.2123149E+00 |
| 10 | -7.5385747 | -4.4118955E-02 | 2.4943152E-01 | -6.9190473E-02 | -1.5949792E-01 | -1.1289235E-02 | 5.7510037E-02 | 5.324158E-02 |
| 11 | -30.177268 | -1.4653932E-01 | 8.3142565E-02 | 5.8581337E-02 | -5.4434105E-02 | -2.781558E-02 | 2.7664655E-02 | 5.7095066E-04 |
| 12 | -10.0748999 | -3.6252001E-01 | -2.8734485E-01 | 5.3460522E-01 | -1.2690232E-01 | -9.8506193E-02 | 5.9999193E-02 | -9.2781506E-03 |
| 13 | -5.225982 | -1.7105206E-01 | -5.3611639E-02 | 1.8785365E-01 | -1.2099698E-01 | 1.7083394E-02 | 1.4549274E-02 | -7.9100825E-03 |

| surface | A10 |
|---|---|
| 2 | 1.2830653E+00 |
| 3 | 9.6365554E-01 |
| 4 | 1.8579091E+00 |
| 5 | -8.9346778E-01 |
| 6 | -1.2559998E+00 |
| 7 | 4.8680547E+00 |
| 8 | 3.2722538E-02 |
| 9 | 4.7203674E-01 |
| 10 | -3.4841967E-02 |
| 11 | -2.3676939E-03 |
| 12 | -1.7894119E-04 |
| 13 | 1.2884735E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.038 | mm | 0.0122 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.935 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
