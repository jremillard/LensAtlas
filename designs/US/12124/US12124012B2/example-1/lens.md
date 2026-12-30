# Miniature camera lens, 7 elements, 6.803076 mm, f/1.69

- lens: US12124012B2/example-1
- source: US12124012B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.803076
- f_number: 1.69
- half_field_deg: 41.084
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 7
elements and 14 aspheric surfaces. The focal length is 6.803076 mm at f/1.69, with a half field of
41.084 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.69 (focal length divided by entrance pupil diameter).
- Half field: 41.084 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.891 | air | stop |
| 2 | 2.53201 | 1.12198 | 1.544299 / 55.932898 | element 1, asphere |
| 3 | 8.639813 | 0.154289 | air | asphere |
| 4 | 10.90822 | 0.29 | 1.670745 / 19.238925 | element 2, asphere |
| 5 | 5.456026 | 0.489474 | air | asphere |
| 6 | 13.97149 | 0.493214 | 1.614225 / 25.587089 | element 3, asphere |
| 7 | 24.69818 | 0.391396 | air | asphere |
| 8 | infinity | 0.36099 | 1.670745 / 19.238925 | element 4, asphere |
| 9 | infinity | 0.512943 | air | asphere |
| 10 | -14.09058 | 0.526364 | 1.544299 / 55.982898 | element 5, asphere |
| 11 | -59.14013 | 0.182077 | air | asphere |
| 12 | 2.47584 | 0.58 | 1.534811 / 55.685662 | element 6, asphere |
| 13 | 4.69058 | 0.903255 | air | asphere |
| 14 | 64.15872 | 0.694028 | 1.534811 / 55.685662 | element 7, asphere |
| 15 | 3.038516 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.516798 / 64.198266 | filter or cover glass |
| 17 | infinity | 0.519154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.07347752 | -7.350124E-03 | 1.6727195E-02 | -1.9189441E-02 | 1.3519792E-02 | -5.98185E-03 | 1.659517E-03 | -2.792E-04 | 2.58579E-05 | -1.03555E-06 |
| 3 | 3.887485 | -2.5600489E-02 | 1.216932E-02 | -3.79899E-03 | 7.89781E-04 | -1.09263E-04 | -7.81204E-06 | 7.17608E-06 | -1.09722E-06 | 2.84198E-08 |
| 4 | 4.274321 | -5.1680298E-02 | 4.1325944E-02 | -2.0037629E-02 | 1.0887306E-02 | -6.677716E-03 | 3.208465E-03 | -9.64738E-04 | 1.59978E-04 | -1.11425E-05 |
| 5 | -17.26533 | -2.6980867E-02 | 5.0721778E-02 | -3.7807779E-02 | 1.2408522E-02 | 1.2979672E-02 | -1.8314502E-02 | 9.664702E-03 | -2.44944E-03 | 2.48357E-04 |
| 6 | 0 | -2.9936299E-02 | 3.0310832E-02 | -6.7108538E-02 | 9.050288E-02 | -7.455881E-02 | 3.7656322E-02 | -1.1328795E-02 | 1.845613E-03 | -1.2243E-04 |
| 7 | 0 | -2.2911786E-02 | 1.455306E-03 | 5.06548E-03 | -2.0603644E-02 | 2.7358467E-02 | -1.862522E-02 | 6.981059E-03 | -1.372275E-03 | 1.10889E-04 |
| 8 | -1.000726 | 5.545966E-03 | -5.5934667E-02 | 5.5639145E-02 | -3.8152458E-02 | 1.7321951E-02 | -4.914551E-03 | 7.65153E-04 | -4.01085E-05 | -2.47698E-06 |
| 9 | -1.005579 | 5.638703E-03 | -2.1960964E-02 | 4.277223E-03 | 4.897517E-03 | -4.254442E-03 | 1.585406E-03 | -3.15175E-04 | 3.23309E-05 | -1.3455E-06 |
| 10 | 6.31494 | 2.6301146E-02 | -1.5729995E-02 | 4.852265E-03 | -1.038249E-03 | 1.60452E-04 | -1.70141E-05 | 1.14874E-06 | -4.38784E-08 | 7.15155E-10 |
| 11 | 2.34207 | -4.1578235E-02 | 1.5274116E-02 | -4.86144E-03 | 1.258953E-03 | -2.15468E-04 | 2.29263E-05 | -1.46573E-06 | 5.17458E-08 | -7.77513E-10 |
| 12 | -1 | -3.4748332E-02 | 4.46897E-03 | -2.826077E-03 | 7.91673E-04 | -1.1206E-04 | 9.1853E-05 | -4.45145E-07 | 1.1888E-08 | -1.35204E-10 |
| 13 | -6.92228 | 3.514441E-02 | -1.9291536E-02 | 4.369233E-03 | -6.00712E-04 | 5.43299E-05 | -3.31251E-05 | 1.32286E-07 | -3.12159E-09 | 3.28661E-11 |
| 14 | 1.927344 | -6.0900698E-02 | 1.6490266E-02 | -2.189494E-03 | 1.60414E-04 | -6.27045E-06 | 8.77611E-08 | 2.30013E-09 | -1.03903E-10 | 1.13974E-12 |
| 15 | -11.35404 | -3.1295247E-02 | 6.540811E-03 | -9.47891E-04 | 8.97707E-05 | -5.46115E-06 | 2.10211E-07 | -4.92542E-09 | 6.42235E-11 | -3.61784E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.803076 | mm | 0.0272 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
- The rays near the axis meet, but not those of the outer field, while other examples of the patent
  are sharp. The table agrees with the text and no single change of sign or power explains it, so
  more than one term may be misprinted.
