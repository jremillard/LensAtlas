# Miniature camera lens, 6 elements, 1.31 mm, f/2.0

- lens: US8902516B2/example-17
- source: US8902516B2
- example: Example 17, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 1.31 mm at f/2.0.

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
| 1 | 17.072 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.8454 | 2.76434 | air |  |
| 3 | -11.5218 | 1.10069 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.9329 | 1.39107 | air | asphere |
| 5 | 3.5446 | 3.13824 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 9.0612 | 0.37228 | air | asphere |
| 7 | infinity | 0.3002 | air | stop |
| 8 | 5.9129 | 2.61003 | 1.618 / 63.3 | element 4 |
| 9 | -3.0024 | 0.2 | air |  |
| 10 | -14.9178 | 0.8 | 1.6336 / 23.6 | element 5, asphere |
| 11 | 3.4594 | 0.15 | air | asphere |
| 12 | 3.9457 | 2.66775 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.248 | 1.45 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.9816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 2.9435396E-02 | -1.4177565E-03 | -1.0271427E-03 | -1.9574916E-04 | -1.4033216E-05 | 4.3022442E-06 | 2.2548755E-06 |
| 4 | -1.0 | 6.323788E-02 | -2.0998794E-02 | 1.3045598E-02 | 6.13067E-03 | -1.6516443E-04 | -9.4895306E-04 | -4.7216004E-04 |
| 5 | -1.0 | 1.1524321E-03 | 1.2825813E-02 | 1.5024288E-03 | 1.1291876E-03 | 4.4383361E-04 | -2.5270545E-04 | -2.2637358E-04 |
| 6 | -1.0 | -2.4666675E-03 | 2.8157943E-02 | -1.3113929E-02 | -4.9130077E-03 | 2.1988229E-02 | 1.448864E-02 | -9.9426912E-03 |
| 10 | 0 | -5.6487593E-03 | -1.544911E-02 | -1.3697411E-05 | -2.5443167E-05 | -2.3666339E-04 | -3.8604781E-05 | 9.1489687E-05 |
| 11 | 0 | -1.4999331E-02 | -8.6372961E-03 | -2.1505026E-03 | -6.1354508E-05 | 1.3235293E-04 | 5.7819817E-05 | 1.2395774E-05 |
| 12 | -1.0 | -3.0707778E-03 | -6.3073038E-03 | 7.3331087E-04 | 3.1518354E-04 | 4.7399959E-05 | 5.3470188E-06 | 2.8448009E-06 |
| 13 | -1.0 | -5.6048503E-03 | 1.6289539E-02 | -2.5669546E-03 | -7.5138339E-04 | 1.0700628E-04 | 1.2647514E-04 | 4.0657515E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 6.7730233E-07 | 1.3681069E-07 | 1.0802148E-08 | -7.3223196E-09 | -3.9428358E-09 | -1.2191358E-09 | -1.8518535E-10 |
| 4 | -1.512345E-04 | -2.3243903E-05 | 1.0008595E-05 | 1.1485179E-05 | 6.3733967E-06 | 2.2240061E-06 | 2.6515664E-07 |
| 5 | -4.014489E-05 | 3.4685321E-05 | 2.4636511E-05 | 6.8697121E-06 | -1.1088391E-06 | -2.2864177E-06 | -1.2852731E-06 |
| 6 | -2.2992864E-02 | -1.4135637E-02 | 1.946362E-02 | -1.3722125E-02 | 8.5745911E-02 | -7.552207E-02 | -3.635972E-02 |
| 10 | 8.5241718E-05 | 2.5745442E-05 | -2.7635685E-05 | 0 | 0 | 0 | 0 |
| 11 | 6.3328409E-07 | -1.1241963E-06 | -2.8380372E-07 | 0 | 0 | 0 | 0 |
| 12 | 1.8194423E-06 | 6.3883485E-07 | 5.5540427E-08 | -1.244435E-07 | -8.8088469E-08 | -3.3302139E-08 | -4.0048431E-09 |
| 13 | 6.8548781E-06 | -1.6399011E-06 | -1.4808007E-06 | -5.4159082E-07 | -5.656906E-08 | 6.8961522E-08 | 5.973263E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.8000483E-11 | 4.3070595E-11 | 6.6725349E-12 | -2.6882543E-12 |
| 4 | -3.3488685E-07 | -3.062774E-07 | -1.1644221E-07 | 6.9038745E-08 |
| 5 | -1.8694037E-07 | 2.048022E-07 | 2.0068691E-07 | -6.5659299E-08 |
| 6 | 1.1760476E-01 | -1.1114909E-01 | 4.2269099E-02 | -2.0315415E-03 |
| 12 | 5.8736764E-09 | 3.3824856E-09 | -3.0079628E-10 | -2.6066932E-10 |
| 13 | -2.3215205E-08 | 9.906876E-09 | -5.844357E-09 | 9.5513453E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | lens table of Example 17 in text.md |
| f_element1 | focal length of element 1 in air |  | -9.12 | mm | 0.073 | printed | lens table of Example 17 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.01 | mm | 0.0241 | printed | lens table of Example 17 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.36 | mm | 0.0349 | printed | lens table of Example 17 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.6 | mm | 0.051 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A20 of surface 5 is -6.5659299E-08, the patent text has -6.5659299E-06. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
