# Camera lens, 6 elements, 1.38 mm, f/2.0

- lens: US8902516B2/example-1
- source: US8902516B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.38 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.33 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.2821 | 2.41086 | air |  |
| 3 | -10.9675 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 2.0822 | 1.10385 | air | asphere |
| 5 | 3.4282 | 2.7 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 11.0506 | 0.34979 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.7259 | 2.65027 | 1.755 / 52.3 | element 4 |
| 9 | -3.2121 | 0.2 | air |  |
| 10 | -4.324 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 5.7712 | 2.64633 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.3745 | 2 | air | asphere |
| 14 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.37877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.8300528E-02 | -1.2203921E-03 | -1.3342639E-03 | -2.930606E-04 | -3.0697136E-05 | 3.7714415E-06 | 3.0298547E-06 |
| 4 | -1.0 | 8.0386138E-02 | -3.0984205E-02 | 2.3277895E-02 | 9.971309E-03 | 3.6442103E-04 | -1.1873853E-03 | -7.1877181E-04 |
| 5 | -1.0 | -3.3483114E-04 | 2.0468558E-02 | 2.5143483E-03 | 1.8796711E-03 | 5.4332978E-04 | -3.4104862E-04 | -2.7491475E-04 |
| 6 | -1.0 | -1.5762733E-04 | 1.5962589E-02 | 1.2794484E-02 | -1.9154762E-02 | 1.241189E-02 | 2.0822314E-02 | -4.7699952E-04 |
| 12 | -1.0 | 3.2297689E-03 | -7.4060853E-03 | 5.6984069E-04 | 4.9705503E-04 | 1.0922267E-04 | 1.0909132E-05 | -9.6273651E-07 |
| 13 | -1.0 | -2.165842E-03 | 1.498016E-02 | -1.6913242E-03 | -7.759667E-04 | 1.4460435E-05 | 9.3129201E-05 | 3.4470693E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0247916E-06 | 2.3522192E-07 | 3.0377619E-08 | -5.3078151E-09 | -4.5298394E-09 | -1.6702149E-09 | -3.708376E-10 |
| 4 | -2.9007732E-04 | -8.391103E-05 | -1.1054129E-05 | 6.4658723E-06 | 6.4987795E-06 | 3.3257377E-06 | 1.1299315E-06 |
| 5 | -4.3236723E-05 | 4.4585419E-05 | 3.1191005E-05 | 8.5866426E-06 | -1.6627707E-06 | -3.2222937E-06 | -1.9037596E-06 |
| 6 | -1.9440064E-02 | -1.7745559E-02 | 1.3102408E-02 | -1.8435194E-02 | 8.3527067E-02 | -7.3097711E-02 | -3.3379937E-02 |
| 12 | -8.0044142E-07 | -3.9501979E-07 | -2.223084E-07 | -1.5412219E-07 | -6.7353491E-08 | -1.5631228E-08 | 4.3939708E-09 |
| 13 | 6.3519131E-06 | -1.5002912E-06 | -1.4117923E-06 | -4.9131247E-07 | -3.5293605E-08 | 7.6053938E-08 | 8.3618963E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.0657146E-11 | 3.8213084E-11 | 8.1555895E-12 | -1.1452319E-12 |
| 4 | 1.2187485E-07 | -1.3545855E-07 | -9.6552895E-08 | 1.7808281E-08 |
| 5 | -4.5910144E-07 | 1.5048991E-07 | 2.1783866E-07 | -3.9255842E-08 |
| 6 | 1.2155611E-01 | -1.1001173E-01 | 4.0730415E-02 | -4.0146188E-03 |
| 12 | 8.1232698E-09 | 3.9200026E-09 | -5.3565231E-10 | -4.8031671E-10 |
| 13 | -2.2757698E-08 | 9.8934239E-09 | -5.8430684E-09 | 9.1165409E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.49 | mm | 0.0599 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.19 | mm | 0.0255 | printed | lens table of Example 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.69 | mm | 0.0375 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
