# Miniature camera lens, 5 elements, 3.826 mm, f/2.01

- lens: US9274319B2/example-7
- source: US9274319B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.826
- f_number: 2.01
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.826 mm at f/2.01, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.40767 | 0.641 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -9.83659 | 0.112 | air | asphere |
| 4 | -2.42423 | 0.275 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 69.74598 | 0.255 | air | asphere |
| 6 | 4.71474 | 0.281 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 6.49833 | 0.38 | air | asphere |
| 8 | -1.90504 | 0.524 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.06918 | 0.471 | air | asphere |
| 10 | -11.99865 | 0.354 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.83277 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.25387995 | -1.2108971E-01 | -1.6320763E-01 | 6.7872343E+00 | -2.8032242E+01 | 4.8976817E+01 | -2.5206855E+01 | -4.6081241E+01 |
| 3 | -11.000009 | -1.2616134E+00 | 2.4311833E+01 | -1.9173218E+02 | 8.3411397E+02 | -2.100585E+03 | 2.8499484E+03 | -1.1643528E+03 |
| 4 | -1.11309304 | 4.8849889E-01 | 9.7344465E-01 | -5.4123915E+00 | 2.6697445E+00 | 1.8226113E+01 | -1.8603726E+01 | -4.2038277E+01 |
| 5 | -11.000009 | 3.7199068E-01 | 2.9893156E-01 | -2.5096218E+00 | 4.3888843E+00 | 2.7997711E+00 | -2.9781939E+01 | 4.8042566E+01 |
| 6 | -6.750334 | 1.6606073E-01 | -1.1109723E+00 | 4.3310918E+00 | -2.5189389E+01 | 8.4868527E+01 | -1.2001491E+02 | -1.5635857E+01 |
| 7 | 9.000009 | 8.1808756E-03 | 2.1928292E-02 | -5.3214958E-01 | -4.6553334E-01 | 5.6673603E+00 | -1.0949152E+01 | 7.9826853E+00 |
| 8 | 0.6181914 | 5.4894637E-02 | -3.631552E+00 | 3.371109E+01 | -1.4369376E+02 | 3.483177E+02 | -4.8798434E+02 | 3.2400874E+02 |
| 9 | -2.0116597 | 1.6410926E-01 | -2.1382469E+00 | 9.7819479E+00 | -2.6166887E+01 | 4.574199E+01 | -5.6922321E+01 | 5.7519198E+01 |
| 10 | -11.000015 | -4.1351382E-01 | 2.0685786E-01 | 2.8515367E-01 | -6.297565E-02 | -3.6133859E-01 | 2.1212622E-01 | 5.3531033E-02 |
| 11 | -1.26583118 | -6.2636623E-01 | 4.5803563E-01 | 3.2740894E-01 | -6.7622051E-01 | 3.900807E-01 | -7.9616843E-02 | -1.0325713E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 8.9458274E+01 | -5.9174619E+01 | 5.6737468E+00 | 1.6476693E+01 | -1.130346E+01 | 2.7292099E+00 |
| 3 | -1.9399095E+03 | 2.1428917E+03 | 1.2427912E+03 | -3.408221E+03 | 2.2154681E+03 | -5.0346587E+02 |
| 4 | 6.3700173E+01 | 3.0279918E+01 | -6.5012405E+01 | -3.8418526E+01 | 8.4965026E+01 | -3.1604017E+01 |
| 5 | 4.2698928E+00 | -9.6972205E+01 | 1.2177533E+02 | -7.5109246E+01 | 3.0019274E+01 | -7.3907198E+00 |
| 6 | 2.0975378E+02 | -1.1271735E+02 | -1.4300352E+02 | 1.2178101E+02 | 3.6465963E+01 | -4.007209E+01 |
| 7 | -6.4384686E+00 | 1.2065571E+01 | 1.3818045E+00 | -2.9587431E+01 | 3.0152934E+01 | -9.4105584E+00 |
| 8 | 5.9915975E+01 | -2.4266492E+02 | 8.756018E+01 | 8.3718692E+01 | -7.7836362E+01 | 1.8565257E+01 |
| 9 | -5.3477012E+01 | 4.4329416E+01 | -2.8044601E+01 | 1.173789E+01 | -2.8304059E+00 | 2.9692006E-01 |
| 10 | -4.7994342E-02 | -1.1869924E-02 | 1.0372074E-02 | -2.3138292E-04 | -6.4392027E-04 | 8.0226256E-05 |
| 11 | -8.3168406E-03 | 9.7299034E-03 | -3.7663742E-03 | 5.7787457E-04 | 3.2625287E-05 | -1.6221991E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.826 | mm | 0.0153 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.028 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
