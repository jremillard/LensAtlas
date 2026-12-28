# Camera lens, 8 elements, 23.723 mm, f/2.06

- lens: US11209662B2/example-4
- source: US11209662B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.723
- f_number: 2.06
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 23.723 mm at f/2.06, with a half field of 31
degrees.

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
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.25005 | 0.9 | 1.51742 / 52.43 | element 1 |
| 2 | 25.0893 | 7.16 | air |  |
| 3 | 14.4433 | 2.83 | 1.72916 / 54.68 | element 2 |
| 4 | 52.81273 | 0.8 | air |  |
| 5 | infinity | 6.19 | air | stop |
| 6 | -12.97731 | 1.51 | 1.92286 / 18.9 | element 3 |
| 7 | 249.98955 | 0.12 | air |  |
| 8 | 339.9595 | 3.46 | 2.001 / 29.13 | element 4 |
| 9 | -14.7355 | 0.2 | air |  |
| 10 | 19.94176 | 3.55 | 1.80139 / 45.45 | element 5, asphere |
| 11 | 43.21446 | 2.86 | air | asphere |
| 12 | -8.88254 | 2.33 | 1.7725 / 49.46 | element 6, asphere |
| 13 | -6.93663 | 1.99 | air | asphere |
| 14 | -10.80159 | 1.1 | 1.8061 / 40.73 | element 7, asphere |
| 15 | -398.60564 | 0.5 | air | asphere |
| 16 | 88.19997 | 2.05 | 2.0033 / 28.27 | element 8 |
| 17 | infinity | 2.3 | air |  |
| 18 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 2.273337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 1.2361536E-04 | -1.7952705E-04 | 1.2156857E-04 | -4.5631133E-05 | 6.9488431E-06 | 1.0286466E-06 | -6.2296967E-07 |
| 11 | -1 | 6.7715842E-04 | -4.1425341E-04 | 1.2653966E-04 | 6.1054567E-06 | -1.0862466E-05 | 1.3853889E-06 | 3.2594406E-07 |
| 12 | -1 | 7.3375926E-04 | 4.0577516E-05 | 2.1507325E-05 | 9.2743038E-05 | -1.6663577E-05 | -3.3484268E-06 | 1.030014E-06 |
| 13 | -1 | -3.4225886E-04 | 1.6788827E-03 | -2.2451202E-04 | 3.9677625E-05 | 8.8117044E-06 | -5.1320845E-06 | 1.9937443E-07 |
| 14 | -0.1 | -4.5371352E-05 | 2.3464362E-03 | 2.859333E-04 | -1.5325818E-04 | -2.2409897E-05 | 7.5838102E-06 | 8.4926897E-07 |
| 15 | -0.1 | -9.9084334E-04 | 1.8050948E-03 | 5.7894773E-05 | -1.491805E-04 | 6.3781714E-06 | 5.4202711E-06 | -4.9708598E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 6.473795E-08 | 1.2179748E-08 | -3.0532056E-09 | 2.4412558E-11 | 4.7053928E-11 | -3.2771863E-12 | -2.7597934E-13 |
| 11 | -9.5926166E-08 | -2.7143511E-10 | 2.565551E-09 | -1.9885188E-10 | -3.0190412E-11 | 4.4126934E-12 | 1.0001027E-13 |
| 12 | 1.9066379E-08 | -2.7359678E-08 | 1.2662273E-09 | 3.7431375E-10 | -3.1183411E-11 | -2.7344506E-12 | 3.1687969E-13 |
| 13 | 1.8340978E-07 | -1.9861605E-08 | -3.1019306E-09 | 5.2819868E-10 | 2.1406287E-11 | -6.6702412E-12 | 2.7162213E-14 |
| 14 | -2.567046E-07 | -1.8649679E-08 | 5.6963902E-09 | 2.4690638E-10 | -8.1081292E-11 | -1.9950289E-12 | 7.2304074E-13 |
| 15 | -1.0474742E-07 | 1.4408163E-08 | 1.0394955E-09 | -2.205314E-10 | -3.2950819E-12 | 1.9001009E-12 | -2.9929285E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | 3.7610267E-14 | -1.5761267E-16 | -1.3311089E-16 | 4.8479742E-18 |
| 11 | -3.9589315E-14 | 8.9243256E-16 | 1.2997048E-16 | -5.9047709E-18 |
| 12 | 8.9334538E-15 | -1.4594673E-15 | -8.5882191E-18 | 2.5198886E-18 |
| 13 | 4.2461358E-14 | -1.2186808E-15 | -1.0554479E-16 | 4.5661429E-18 |
| 14 | 8.6925197E-15 | -3.6487667E-15 | -1.6806793E-17 | 8.0797604E-18 |
| 15 | -8.6762054E-15 | 2.9780036E-16 | 1.6470191E-17 | -7.6848746E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.723 | mm | 0.0949 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from surface 17, plane plates counted as thickness / index |  | 5.43 | mm | 0.0217 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.0 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
- The printed Bf is measured in air from the flat rear face of the last lens (surface 17).
