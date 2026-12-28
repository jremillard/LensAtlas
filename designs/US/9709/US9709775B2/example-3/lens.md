# Miniature camera lens, 6 elements, 3.141 mm, f/2.17

- lens: US9709775B2/example-3
- source: US9709775B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.141
- f_number: 2.17
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.141 mm at f/2.17, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.48833 | 0.487 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 4.94686 | 0.23 | air | asphere |
| 4 | 9.48752 | 0.262 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.22265 | 0.1 | air | asphere |
| 6 | 2.7336 | 0.394 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 10.3223 | 0.242 | air | asphere |
| 8 | -5.56426 | 0.412 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.93148 | 0.1 | air | asphere |
| 10 | -2.56865 | 0.416 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -2.77281 | 0.1 | air | asphere |
| 12 | 3.50256 | 0.277 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.76788 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.68257158 | -3.2195554E-02 | 2.3384061E-01 | -5.4227796E-01 | 1.3543725E+00 | -3.0713466E+00 | 4.5793308E+00 | -3.3716337E+00 |
| 3 | 4.9306869 | 2.3646292E-02 | -3.910422E-01 | 1.1377927E+00 | -2.3349203E+00 | 1.4698015E+00 | 1.0524741E+00 | -2.0412804E+00 |
| 4 | 2.1860734 | 2.7303158E-02 | -7.0830188E-01 | 1.4777689E+00 | -4.2624399E+00 | 7.0274707E+00 | -6.0825041E+00 | 5.8602734E-01 |
| 5 | -44.464563 | 4.0796052E-02 | -3.5465782E-01 | 2.2656166E+00 | -8.2905427E+00 | 1.542208E+01 | -1.6200867E+01 | 8.8596831E+00 |
| 6 | -17.381588 | -7.8345386E-02 | 3.290795E-01 | -1.0921537E+00 | 1.8087664E+00 | -3.5178441E-01 | -2.437671E+00 | 2.6430564E+00 |
| 7 | -26.488489 | -1.773106E-01 | 1.2865579E+00 | -7.0576993E+00 | 2.128361E+01 | -3.8378604E+01 | 4.0864589E+01 | -2.3807256E+01 |
| 8 | -38.260327 | 2.2423059E-02 | -4.1302562E-01 | 6.9698079E-01 | -2.2257419E-01 | -8.2435076E-02 | -1.1584125E-01 | 1.6163226E-02 |
| 9 | -3.5839109 | -1.413747E-01 | 1.6266491E-01 | -5.4998574E-01 | 2.077071E+00 | -3.4241627E+00 | 3.5039619E+00 | -2.0282701E+00 |
| 10 | -6.983068 | -1.1335939E-01 | 2.8060636E-01 | 2.9339088E-02 | -2.6905658E-01 | -5.5886652E-02 | 1.2845378E-01 | 5.8728703E-02 |
| 11 | -51.000009 | -1.1519417E-01 | 4.1546693E-02 | 1.6553685E-02 | -1.5400149E-02 | -7.5137309E-03 | 1.0760256E-02 | -7.8008349E-04 |
| 12 | -12.486844 | -3.1337462E-01 | -2.4526984E-01 | 4.2310236E-01 | -8.3722667E-02 | -7.2547268E-02 | 3.7571279E-02 | -5.2873743E-03 |
| 13 | -5.0612259 | -1.6337009E-01 | -8.5663178E-02 | 2.2641286E-01 | -1.348963E-01 | 1.2709219E-02 | 1.8553809E-02 | -8.3894149E-03 |

| surface | A10 |
|---|---|
| 2 | 6.9025474E-01 |
| 3 | 5.6396366E-01 |
| 4 | 1.762868E+00 |
| 5 | -1.8202624E+00 |
| 6 | -8.7318318E-01 |
| 7 | 5.8592451E+00 |
| 8 | 3.7500877E-02 |
| 9 | 4.7225907E-01 |
| 10 | -4.8419546E-02 |
| 11 | -7.3709948E-04 |
| 12 | 8.7599241E-07 |
| 13 | 1.1958322E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.141 | mm | 0.0126 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.977 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
