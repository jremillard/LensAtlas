# Miniature camera lens, 5 elements, 4.38 mm

- lens: US9568711B2/example-4
- source: US9568711B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 2.5
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.38 mm.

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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.578 | 0.65 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -5.5484 | 0.05 | air | asphere |
| 4 | 43 | 0.31 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.1273 | 0.52 | air | asphere |
| 6 | -23.7349 | 0.33 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 12.0186 | 0.28 | air | asphere |
| 8 | -3.1242 | 1.01 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.1474 | 0.3 | air | asphere |
| 10 | -2.9268 | 0.45 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.6899 | 0.31 | air | asphere |
| 12 | infinity | 0.34 | 1.567 / 37.8 |  |
| 13 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17467056 | -5.311656E-02 | 4.9355381E-01 | -3.3247064E+00 | 2.0705444E+01 | -1.0773406E+02 | 4.1469676E+02 | -1.1511283E+03 |
| 3 | -32.57815 | -6.7343416E-02 | 4.2104595E-01 | -7.7735971E-01 | -7.3795147E-01 | 4.4114101E+00 | -4.5711948E+00 | -1.9030956E+00 |
| 4 | -0.999999979497 | -4.8285773E-03 | 8.9375546E-02 | -1.6881356E-01 | 5.3520389E+00 | -4.2983759E+01 | 1.8618436E+02 | -5.2603081E+02 |
| 5 | -0.76603626 | 6.2966079E-02 | -3.9838763E-01 | 1.4269881E+00 | -2.4436265E+00 | 9.4625508E-01 | 4.2159426E+00 | -6.3162309E+00 |
| 6 | -1074728 | -1.2274269E-01 | 5.1591978E-01 | -2.3965251E+00 | 4.076452E+00 | -1.4720642E+00 | -5.9227975E+00 | 8.8615872E+00 |
| 7 | 63.934996 | 8.4711794E-03 | -3.8352307E-01 | 2.4283318E+00 | -1.4145653E+01 | 5.7077279E+01 | -1.6574719E+02 | 3.5345618E+02 |
| 8 | -1.19759307 | -5.3099543E-02 | 1.407014E-01 | 3.4814347E-01 | -3.8781465E+00 | 1.5207278E+01 | -3.9220165E+01 | 7.2940966E+01 |
| 9 | -1.52185119 | -3.6432294E-02 | 2.8864268E-01 | -5.0013615E-01 | 2.3963613E+00 | -8.7947488E+00 | 2.0292226E+01 | -3.2580762E+01 |
| 10 | -3.1144206 | -6.8601406E-02 | 3.0235716E-01 | -7.7033344E-01 | 1.8300827E+00 | -3.7770434E+00 | 6.0470378E+00 | -7.1864414E+00 |
| 11 | -0.906770053 | 1.474236E-02 | -6.4198807E-01 | 1.0181693E+00 | -1.197647E+00 | 1.5634491E+00 | -2.0978932E+00 | 2.2571046E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 2.326508E+03 | -3.4558363E+03 | 3.7540952E+03 | -2.906255E+03 | 1.5160992E+03 | -4.7608275E+02 | 6.773873E+01 |
| 3 | 4.6328123E+00 | -6.0257669E-01 | 3.5588444E+00 | -1.2503176E+01 | 1.2359142E+01 | -4.9202696E+00 | 6.331292E-01 |
| 4 | 1.0535385E+03 | -1.5466477E+03 | 1.6649007E+03 | -1.2783936E+03 | 6.6042111E+02 | -2.0471387E+02 | 2.8619058E+01 |
| 5 | 1.8949967E+00 | 6.1252745E-02 | 3.8365637E+00 | -3.8472352E+00 | -9.0540861E-01 | 2.595913E+00 | -8.5270172E-01 |
| 6 | -1.9235179E+00 | -2.7759126E+00 | -2.4210174E+00 | 6.9729391E+00 | -4.3922374E+00 | 9.1681448E-01 | -7.7163898E-02 |
| 7 | -5.5578122E+02 | 6.4208056E+02 | -5.3707499E+02 | 3.1584491E+02 | -1.2359148E+02 | 2.8829983E+01 | -3.0412171E+00 |
| 8 | -1.0003591E+02 | 1.0121973E+02 | -7.4708891E+01 | 3.9298635E+01 | -1.404457E+01 | 3.0678746E+00 | -3.0780122E-01 |
| 9 | 3.8293573E+01 | -3.3288895E+01 | 2.109562E+01 | -9.4257519E+00 | 2.8010119E+00 | -4.952669E-01 | 3.934634E-02 |
| 10 | 6.2262795E+00 | -3.8873171E+00 | 1.7230125E+00 | -5.275558E-01 | 1.0590284E-01 | -1.2527048E-02 | 6.6148335E-04 |
| 11 | -1.774055E+00 | 1.0004228E+00 | -4.0107087E-01 | 1.1182906E-01 | -2.0653092E-02 | 2.2729718E-03 | -1.1261623E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.81 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
