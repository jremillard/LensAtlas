# Miniature camera lens, 6 elements, 6.55 mm, f/1.6

- lens: US10139590B2/example-6
- source: US10139590B2
- example: Example 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.55
- f_number: 1.6
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.55 mm at f/1.6, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.14555 | 1.776 | 1.58913 / 61.13 | element 1 |
| 2 | 5.95384 | 1.556 | air |  |
| 3 | infinity | 2.459 | 1.53156 / 55.12 | element 2, asphere |
| 4 | -8.56836 | 1.031 | air | asphere |
| 5 | infinity | -0.161 | air | stop |
| 6 | 10.3724 | 3.414 | 1.755 / 52.32 | element 3 |
| 7 | -10.3724 | 0.224 | air |  |
| 8 | 13.37265 | 0.9 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 4.59151 | 0.185 | air | asphere |
| 10 | 7.11373 | 3.935 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -8.59472 | 0.513 | air | asphere |
| 12 | -16.60786 | 1.613 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 17.47623 | 0.3 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.6743394E-18 | -1.3814853E-03 | -1.9117629E-03 | 1.9175794E-03 | -3.7457426E-04 | -2.5197162E-04 | 1.2096037E-04 |
| 4 | -4.5125808 | -1.5041264E-18 | -3.1222245E-03 | 1.8276427E-03 | -1.2026467E-03 | 2.4192347E-04 | 1.500515E-04 | -6.3310562E-05 |
| 8 | -5.6875697 | 1.3131547E-18 | -1.0841737E-02 | -1.7450137E-03 | 2.0614099E-03 | 1.2592922E-04 | -2.091342E-04 | -4.3616835E-06 |
| 9 | -0.09128628 | 2.1335825E-19 | -1.2582168E-02 | -2.8066712E-03 | 1.3451749E-03 | 9.6883199E-04 | -1.8805522E-04 | -1.4810761E-04 |
| 10 | 0.3070884 | 9.4457943E-18 | 3.703808E-03 | -9.8791002E-04 | -2.2885611E-03 | 1.2375859E-03 | 2.5001224E-04 | -2.0701515E-04 |
| 11 | -6 | -8.3163155E-19 | 2.344207E-03 | 4.5847056E-04 | -8.5479317E-04 | 5.6898761E-04 | -2.6192266E-04 | -1.1631903E-04 |
| 12 | -3.6919965 | 0 | -1.8047519E-03 | 2.8084684E-03 | -3.8535926E-03 | 6.8374809E-04 | 4.731439E-04 | -2.4315516E-04 |
| 13 | -1.94345117 | 1.2683034E-17 | 4.2863339E-04 | -3.889629E-03 | 3.64118E-03 | -9.9084546E-04 | -6.4241972E-04 | 4.2414778E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.7169415E-06 | -1.0160836E-05 | 9.8052225E-07 | 3.5858272E-07 | -5.7194678E-08 | -4.5723709E-09 | 9.3905882E-10 |
| 4 | -4.2322075E-06 | 4.1371081E-06 | 4.2252341E-08 | -8.5789186E-08 | -1.5736199E-08 | 1.9767841E-11 | 7.1276796E-10 |
| 8 | 1.4081E-05 | 5.73208E-07 | -7.967473E-07 | -2.6135779E-08 | 2.6872469E-08 | 4.1629453E-10 | -3.7509514E-10 |
| 9 | 3.8636047E-05 | 6.0110341E-06 | -2.4515069E-06 | -1.1095355E-07 | 9.5454157E-08 | -1.2346253E-09 | -1.6749647E-09 |
| 10 | -3.189043E-06 | 1.3175804E-05 | -1.3521333E-07 | -4.2051345E-07 | -3.8640407E-10 | 4.9832649E-09 | 2.5687554E-10 |
| 11 | 8.6807061E-05 | 9.2583623E-06 | -1.0102199E-05 | -3.9831954E-07 | 5.8672944E-07 | 7.3434633E-09 | -1.3563464E-08 |
| 12 | 1.7043075E-06 | 2.330663E-05 | -3.6632413E-06 | -9.3133915E-07 | 2.4364923E-07 | 1.3672992E-08 | -5.1568292E-09 |
| 13 | -3.1086598E-05 | -2.1756051E-05 | 1.8115394E-06 | 7.9376826E-07 | -3.8905737E-08 | -9.0666643E-09 | -8.0259026E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.55 | mm | 0.0262 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.153 | mm | 0.0166 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
