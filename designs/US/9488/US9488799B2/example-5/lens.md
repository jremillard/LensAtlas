# Miniature camera lens, 6 elements, 4.114 mm, f/2.05

- lens: US9488799B2/example-5
- source: US9488799B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.114
- f_number: 2.05
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.114 mm at
f/2.05, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.78087 | 0.617 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -116.44968 | 0.054 | air | asphere |
| 4 | 4.5939 | 0.26 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 1.94694 | 0.35 | air | asphere |
| 6 | 9.93846 | 0.496 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -56.76214 | 0.36 | air | asphere |
| 8 | 25.14618 | 0.353 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.86982 | 0.086 | air | asphere |
| 10 | -1.3141 | 0.277 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.49127 | 0.328 | air | asphere |
| 12 | -26.0338 | 0.466 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.47787 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.534 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3095166 | -1.2551507E-02 | -7.2375139E-02 | 4.9861618E-01 | -2.1211014E+00 | 4.6481347E+00 | -3.0936577E+00 | -7.3781002E+00 |
| 3 | 8.0720329 | -1.9834487E-01 | -1.281239E+00 | 9.1461098E+00 | -2.9344551E+01 | 6.3156738E+01 | -8.6982579E+01 | 5.969175E+01 |
| 4 | -22.341937 | -4.0699023E-01 | 1.0829156E-01 | 1.2418885E+00 | -6.8506553E-01 | -7.4781311E-01 | -1.2826645E-01 | -1.6855131E-01 |
| 5 | -8.1610948 | -1.3879919E-01 | 1.4477201E-01 | 3.325643E-01 | -5.1078867E-02 | -5.8578248E-01 | 2.2171292E-01 | 1.2244933E-01 |
| 6 | 7.4260955 | -2.8516374E-01 | 7.3539557E-01 | -2.2126228E+00 | 4.8553342E+00 | -7.079255E+00 | 6.7049406E+00 | -4.1285857E+00 |
| 7 | -39.570372 | -3.4376064E-01 | 8.3041082E-01 | -1.6998487E+00 | 1.7990266E+00 | -2.8269103E+00 | 7.4494782E+00 | -9.8784189E+00 |
| 8 | 168.8533 | -2.450148E-01 | 5.8371753E-01 | -9.998459E-01 | 3.4949998E-02 | 9.4995209E-01 | 1.6628424E+00 | -4.8066267E+00 |
| 9 | 0.5164298 | 6.5891705E-02 | 1.0179219E+00 | -2.1206989E+00 | 1.1236896E+00 | -3.9931683E-01 | 1.5690958E+00 | -1.527228E+00 |
| 10 | -4.0157435 | 2.8897475E-01 | 7.4193252E-01 | -1.4550061E+00 | -3.1288501E-01 | 7.3847017E-01 | 8.099641E-01 | -6.5081888E-01 |
| 11 | -0.89990244 | 3.3975006E-01 | 2.7885384E-01 | -6.1372197E-01 | -2.1061099E-01 | 2.4761972E-01 | 4.1266579E-01 | -3.4400008E-01 |
| 12 | 9.689633 | -2.6169216E-01 | 9.877941E-02 | 5.4891382E-02 | -1.1948896E-01 | 7.8651344E-02 | 1.0372418E-02 | -1.9423838E-02 |
| 13 | -6.8744527 | -2.5137022E-01 | 2.1326838E-01 | -7.1869115E-02 | -1.3577181E-04 | 9.4073861E-03 | -2.4432921E-03 | -1.5946088E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.5667973E+01 | -4.4798743E+00 | -1.6015623E+01 | 2.052935E+01 | -1.0077442E+01 | 1.857265E+00 |
| 3 | -7.1654322E+00 | 2.7734453E+01 | -1.1795687E+02 | 1.4633425E+02 | -8.00948E+01 | 1.6890954E+01 |
| 4 | 9.7771549E-01 | 1.6882742E+00 | -2.1955164E+00 | -1.0168053E+00 | 1.6741459E+00 | -3.8600629E-01 |
| 5 | 3.7015849E-01 | -8.2788544E-01 | 1.0826554E+00 | -1.0916055E+00 | 6.0766819E-01 | -1.3231258E-01 |
| 6 | 1.3589706E+00 | -3.607371E+00 | 1.499272E+01 | -2.2893037E+01 | 1.5112202E+01 | -3.6893444E+00 |
| 7 | 4.8722766E+00 | -3.4392536E+00 | 1.078268E+01 | -1.3151072E+01 | 6.6235919E+00 | -1.2143884E+00 |
| 8 | 2.571046E+00 | 1.2657073E+00 | -1.1651404E+00 | -3.1257504E-01 | 3.9452881E-01 | -7.2362663E-02 |
| 9 | -9.1520571E-03 | 7.2300772E-01 | -2.7629391E-01 | -2.5168474E-01 | 2.5377619E-01 | -6.291954E-02 |
| 10 | -2.7239332E-01 | 1.4945534E-01 | 1.0969983E-01 | -5.5276914E-02 | 3.4952213E-03 | -1.3514471E-04 |
| 11 | 5.3049363E-03 | 4.1463188E-02 | -4.2198621E-03 | 1.6099262E-03 | -2.1472455E-03 | 4.2763666E-04 |
| 12 | 1.0177981E-02 | -1.1909635E-02 | 6.8247533E-03 | -1.4254032E-03 | 3.384008E-05 | 1.4575176E-05 |
| 13 | 1.2034386E-03 | -2.8737077E-05 | -3.0764148E-04 | 1.6050041E-04 | -3.5421743E-05 | 3.0306553E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.114 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.073 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
