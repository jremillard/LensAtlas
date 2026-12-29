# Miniature camera lens, 5 elements, 3.767 mm, f/2

- lens: US9274319B2/example-1
- source: US9274319B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.767
- f_number: 2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.767 mm at f/2, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.262 | air | stop |
| 2 | 1.43576 | 0.634 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -12.56934 | 0.092 | air | asphere |
| 4 | -2.35699 | 0.263 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -16.07808 | 0.249 | air | asphere |
| 6 | 5.63909 | 0.264 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 7.63431 | 0.367 | air | asphere |
| 8 | -1.95808 | 0.546 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.14178 | 0.458 | air | asphere |
| 10 | 7.75851 | 0.354 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.38745 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.547 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.84831345 | -1.0454134E-01 | -2.6958694E-01 | 7.2587716E+00 | -2.8048064E+01 | 3.3826067E+01 | 3.9043285E+01 | -1.3942081E+02 |
| 3 | 9.000036 | -7.264442E-01 | 1.2758826E+01 | -8.6664213E+01 | 3.0477755E+02 | -4.6608991E+02 | -3.0826969E+02 | 2.38361E+03 |
| 4 | -4.2768625 | 4.9022628E-01 | 8.2614684E-01 | -4.0624899E+00 | -1.9765907E+00 | 2.8167359E+01 | -3.6761845E+01 | -2.3187133E+01 |
| 5 | 6.7034942 | 4.6789121E-01 | 2.9825689E-01 | -3.2333113E+00 | 6.1099143E+00 | -3.6440001E+00 | -4.4608697E+00 | 6.0853642E+00 |
| 6 | 2.230897 | -7.7254782E-03 | 1.0063226E-01 | -2.2506005E-01 | -4.7276044E+00 | 2.1493248E+01 | -4.0225648E+01 | 2.8184446E+01 |
| 7 | -11.00001 | 5.0041563E-02 | 5.6109469E-05 | -7.2677891E-01 | 1.8236128E+00 | -2.1199288E+00 | -5.3998949E-01 | 4.0293236E+00 |
| 8 | 0.3383687 | -7.1727695E-01 | 9.4585234E+00 | -5.8147083E+01 | 2.0966361E+02 | -4.5360653E+02 | 5.4934823E+02 | -2.1867E+02 |
| 9 | -1.22746098 | -2.2305772E-01 | 5.0516532E+00 | -3.2023084E+01 | 1.0331759E+02 | -1.8987932E+02 | 1.8956656E+02 | -5.2522543E+01 |
| 10 | 5.5610332 | -4.2822713E-01 | 7.9293467E-02 | 4.1716014E-01 | -3.6893183E-02 | -3.5262732E-01 | 7.3058144E-02 | 1.1591844E-01 |
| 11 | -1.37654842 | -6.4688393E-01 | 6.3746941E-02 | 2.1514692E+00 | -4.7105049E+00 | 5.9567842E+00 | -5.2702655E+00 | 3.4922808E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 6.1642095E+01 | 2.0645114E+02 | -3.5642456E+02 | 2.4498692E+02 | -7.7875941E+01 | 8.9233794E+00 |
| 3 | -3.2749909E+03 | -1.1287596E+02 | 5.3135126E+03 | -6.4714377E+03 | 3.4058663E+03 | -6.9948882E+02 |
| 4 | 8.1642056E+01 | -5.6736613E+01 | 5.7746806E+01 | -1.31073E+02 | 1.2452639E+02 | -3.9402224E+01 |
| 5 | 6.8606483E+00 | -1.5133811E+01 | 4.397326E+00 | 6.9587903E+00 | -6.108213E+00 | 1.6181071E+00 |
| 6 | 8.0057402E+00 | -2.0078308E+01 | 3.3260149E+01 | -7.9379791E+01 | 8.31989E+01 | -2.9919267E+01 |
| 7 | -3.9970522E+00 | 1.1727333E+00 | -2.4710029E-01 | 2.6686835E+00 | -3.4001513E+00 | 1.2209693E+00 |
| 8 | -3.4964734E+02 | 6.1184295E+02 | -4.2873837E+02 | 1.5460863E+02 | -2.7244814E+01 | 1.884451E+00 |
| 9 | -1.0380268E+02 | 1.3668683E+02 | -6.9790346E+01 | 1.236295E+01 | 2.129992E+00 | -8.3025679E-01 |
| 10 | -1.4846381E-02 | -2.6262138E-02 | 1.9001913E-03 | 3.5016404E-03 | -4.3132952E-04 | -7.9646632E-05 |
| 11 | -1.8850932E+00 | 8.9978563E-01 | -3.6692393E-01 | 1.0952244E-01 | -1.9734302E-02 | 1.5650554E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.767 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.094 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.262.
