# Miniature camera lens, 5 elements, 3.75 mm, f/2.02

- lens: US9274319B2/example-4
- source: US9274319B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.02
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.75 mm at f/2.02, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.262 | air | stop |
| 2 | 1.43885 | 0.635 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -13.81865 | 0.1 | air | asphere |
| 4 | -2.29167 | 0.263 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -21.8264 | 0.24 | air | asphere |
| 6 | 4.85071 | 0.263 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 6.46919 | 0.354 | air | asphere |
| 8 | -1.96456 | 0.511 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.03042 | 0.446 | air | asphere |
| 10 | -26.11317 | 0.327 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.72738 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.86285982 | -5.4234818E-02 | -1.1819791E-01 | 2.6241389E+00 | -7.9323217E+00 | 1.3167649E+01 | -2.5466405E+01 | 4.4798603E+01 |
| 3 | -8.0076611 | -3.1977046E-01 | 6.207518E+00 | -4.7552452E+01 | 2.1775767E+02 | -6.0797014E+02 | 9.6842286E+02 | -5.9880217E+02 |
| 4 | -7.1243782 | 4.7969938E-01 | 8.4351606E-02 | 4.3908215E-01 | -1.9342767E+01 | 6.5929115E+01 | -6.4529964E+01 | -6.126686E+01 |
| 5 | 9.000048 | 4.7327909E-01 | 6.0950527E-03 | -1.9826252E+00 | 2.9522632E-01 | 1.6440532E+01 | -4.1345649E+01 | 3.7918438E+01 |
| 6 | -10.8442398 | -4.7892243E-02 | -1.6164317E-01 | 6.9405485E+00 | -5.0018582E+01 | 1.4658593E+02 | -1.9373147E+02 | 6.6223449E+01 |
| 7 | 8.9235922 | 9.1654143E-02 | 5.2246119E-03 | -2.7778854E+00 | 8.8248022E+00 | -8.7679024E+00 | -1.7315292E+01 | 7.8492511E+01 |
| 8 | 0.324312 | -7.7067437E-01 | 1.2192175E+01 | -7.9203457E+01 | 2.8820455E+02 | -6.3379339E+02 | 8.3228049E+02 | -5.3848211E+02 |
| 9 | -1.67170753 | 1.5693595E-01 | -6.0103921E-01 | 2.6618617E-01 | 4.7051699E+00 | -1.7168568E+01 | 2.8910623E+01 | -2.3853611E+01 |
| 10 | -2.0719747 | -3.5562368E-01 | 2.0267353E-01 | 1.8414479E-01 | 9.3260807E-02 | -5.5053436E-01 | 3.5015027E-01 | 4.5157945E-02 |
| 11 | -1.086143262 | -6.0725587E-01 | 5.5763959E-01 | -1.0206528E-01 | 1.4056369E-01 | -5.5181593E-01 | 5.8217227E-01 | -2.534613E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -2.3135765E+01 | -4.1168856E+01 | 3.6126687E+01 | 4.5167107E+01 | -6.6909343E+01 | 2.2906379E+01 |
| 3 | -6.6124841E+02 | 1.5953742E+03 | -1.1639155E+03 | 1.8095955E+02 | 1.8323577E+02 | -7.216269E+01 |
| 4 | 1.2963567E+02 | 6.5777501E+01 | -2.5888581E+02 | 1.6157272E+02 | -1.1278136E+00 | -1.8606587E+01 |
| 5 | -6.4575122E+00 | 8.4136618E+00 | -4.7121013E+01 | 5.4842045E+01 | -2.5712614E+01 | 4.4022586E+00 |
| 6 | 2.1711729E+01 | 2.4042348E+02 | -5.3939285E+02 | 4.0698032E+02 | -9.738758E+01 | -8.5024431E+00 |
| 7 | -1.4622206E+02 | 1.4984421E+02 | -5.9580203E+01 | -3.3782352E+01 | 4.4029934E+01 | -1.2959937E+01 |
| 8 | -9.49603E+01 | 4.9714801E+02 | -4.4021903E+02 | 2.0561553E+02 | -5.5140373E+01 | 7.180082E+00 |
| 9 | 4.2860504E+00 | 7.238819E+00 | -3.2801218E+00 | -2.1588996E+00 | 1.9395197E+00 | -4.0497145E-01 |
| 10 | -1.3115015E-01 | 7.3887197E-02 | -3.4671609E-02 | 1.3344559E-02 | -2.8389257E-03 | 2.2595546E-04 |
| 11 | 2.2533443E-02 | 1.265594E-02 | 4.4837489E-03 | -6.3548912E-03 | 1.9856344E-03 | -2.1370545E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.187 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
