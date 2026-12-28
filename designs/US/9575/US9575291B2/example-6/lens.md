# Miniature camera lens, 6 elements, 4.443 mm, f/2.43

- lens: US9575291B2/example-6
- source: US9575291B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.443
- f_number: 2.43
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.443 mm at f/2.43, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.106 | air | stop |
| 2 | 1.92329 | 0.65 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 5.63357 | 0.262 | air | asphere |
| 4 | 4.20108 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.175 | 0.197 | air | asphere |
| 6 | 6.27863 | 0.575 | 1.54492 / 55.89 | element 3, asphere |
| 7 | -7.07172 | 0.56 | air | asphere |
| 8 | -3.34754 | 0.51 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -1.50238 | 0.1 | air | asphere |
| 10 | -9.69235 | 0.467 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -26.38227 | 0.117 | air | asphere |
| 12 | 4.01917 | 0.5 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 1.19557 | 0.65 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.70587001 | 7.1446169E-03 | 2.0478431E-01 | -9.1315281E-01 | 2.5548491E+00 | -4.8766095E+00 | 6.4907763E+00 | -5.6174528E+00 |
| 3 | 0.6340303 | 1.3532933E-02 | -8.7353208E-01 | 4.6634469E+00 | -1.3848113E+01 | 2.433427E+01 | -2.4430232E+01 | 1.318434E+01 |
| 4 | 7.0489309 | -1.9773762E-01 | -6.6058641E-02 | 5.2848567E-01 | -1.8479855E+00 | 3.830087E+00 | -3.7877472E+00 | 3.8717371E-01 |
| 5 | -25.647325 | 1.2147793E-01 | 3.3205403E-01 | -1.9595214E+00 | 2.5284201E+00 | 6.0133872E-01 | -4.4024066E+00 | 3.4654912E+00 |
| 6 | 4.8738117 | -6.963227E-01 | 8.0071722E+00 | -4.2266932E+01 | 1.2498172E+02 | -2.1837041E+02 | 2.2062286E+02 | -1.271252E+02 |
| 7 | 14.670689 | -5.3184055E-01 | 4.7470701E+00 | -2.0038891E+01 | 4.8729797E+01 | -7.1614328E+01 | 5.971954E+01 | -1.7255207E+01 |
| 8 | -3.8496477 | -2.1549931E-01 | 1.8810395E+00 | -8.3968667E+00 | 2.1186876E+01 | -3.1927816E+01 | 2.8952481E+01 | -1.6380685E+01 |
| 9 | -4.1399724 | -4.4950042E-01 | 1.7984109E+00 | -3.7639812E+00 | 4.243658E+00 | -1.4348327E+00 | -2.5342008E+00 | 3.5468642E+00 |
| 10 | -16.589123 | -1.6534692E-01 | 4.2113602E-01 | 1.3827822E-01 | -1.3618212E+00 | 1.139181E+00 | 6.3177614E-01 | -1.6315764E+00 |
| 11 | -3.1852316 | -2.3867662E-02 | 6.4814381E-02 | -1.785269E-01 | 1.7959854E-01 | -1.1584006E-01 | 5.3844735E-02 | -6.8253492E-03 |
| 12 | 0.168987 | -2.1019752E-01 | -3.3326888E-01 | 6.1313503E-01 | -4.9460008E-02 | -5.014511E-01 | 4.6025397E-01 | -1.9869943E-01 |
| 13 | -5.6455537 | 2.0314502E-01 | -1.5242111E+00 | 3.2296721E+00 | -3.5372474E+00 | 2.1368907E+00 | -5.4641385E-01 | -1.2335906E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.6932888E+00 | 3.5757502E+00 | -6.7122108E+00 | 5.6498782E+00 | -2.491267E+00 | 4.6296679E-01 |
| 3 | -9.6783829E+00 | 2.2018117E+01 | -2.9878653E+01 | 2.0432888E+01 | -6.9502538E+00 | 9.4859954E-01 |
| 4 | 9.6043596E-01 | 3.8537603E+00 | -8.0995288E+00 | 5.982367E+00 | -2.0048214E+00 | 2.8697813E-01 |
| 5 | 3.5290957E-01 | -1.2625379E+00 | -2.2678025E-01 | 6.6187003E-01 | -2.0641301E-01 | 7.5993279E-03 |
| 6 | 9.9683821E+01 | -2.0471014E+02 | 2.7355265E+02 | -1.9386371E+02 | 7.077323E+01 | -1.0604262E+01 |
| 7 | -1.6403082E+01 | 2.0118626E+01 | -9.7694668E+00 | 2.8660121E+00 | -7.1722691E-01 | 1.2858334E-01 |
| 8 | 9.8082993E+00 | -1.1766155E+01 | 1.1930042E+01 | -6.9703039E+00 | 2.1553599E+00 | -2.7775494E-01 |
| 9 | -1.4239883E+00 | -5.2500798E-01 | 7.9856209E-01 | -3.6036083E-01 | 7.8517961E-02 | -7.0705335E-03 |
| 10 | 1.0649554E+00 | -1.9022279E-01 | -1.2775432E-01 | 8.5763828E-02 | -2.0443903E-02 | 1.8250709E-03 |
| 11 | -6.0845053E-03 | 2.0975717E-03 | -1.4335784E-05 | 1.6875953E-05 | -2.9956023E-05 | 3.6562673E-06 |
| 12 | 7.9442178E-02 | -5.7071795E-02 | 3.4622365E-02 | -1.2024816E-02 | 2.181135E-03 | -1.6272852E-04 |
| 13 | 1.2067704E-01 | -1.7014856E-02 | -1.0173925E-02 | 4.8969926E-03 | -8.4545446E-04 | 5.4544593E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.443 | mm | 0.0178 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.139 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
