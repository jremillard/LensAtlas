# Folded phone camera lens, 4 elements, 11.19 mm, f/2.59

- lens: US12078868B2/example-9
- source: US12078868B2
- example: Example 9, in text.md
- type: folded phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.19
- f_number: 2.59
- half_field_deg: 13.18
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 4 elements and eight aspheric surfaces. The focal length is 11.19 mm at f/2.59, with a half
field of 13.18 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies
flat in the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.70 behind surface 1, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.252 | 2.571 | 1.534 / 55.663 | element 1, asphere |
| 2 | -7.055 | 0.253 | air | asphere |
| 3 | -10.672 | 0.444 | 1.6397 / 23.5288 | element 2, asphere |
| 4 | 3.302 | 0.309 | air | asphere |
| 5 | 10.322 | 2.569 | 1.6397 / 23.5288 | element 3, asphere |
| 6 | -7.343 | 0.403 | air | asphere |
| 7 | -4.066 | 0.282 | 1.534 / 55.663 | element 4, asphere |
| 8 | -39.758 | 3.804 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.1673 | plate |
| 10 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.763 | 1.6499E-03 | -1.0742E-04 | 5.7901E-06 | -8.6098E-08 | -1.7012E-06 | 1.8672E-07 | -2.7417E-08 |
| 2 | -17.097 | 3.0173E-03 | -1.4633E-03 | 7.0329E-05 | -1.5844E-05 | -3.5031E-06 | 8.0518E-07 | 0 |
| 3 | -75.529 | -6.8586E-03 | 5.5011E-03 | -1.6856E-03 | 2.1537E-04 | 1.247E-05 | -1.0238E-05 | 9.8851E-07 |
| 4 | -0.248 | -8.1487E-03 | 5.651E-03 | -7.1159E-04 | 1.4107E-05 | 3.5178E-04 | 1.651E-05 | 0 |
| 5 | 15.386 | -4.9793E-04 | -4.5018E-04 | -2.682E-04 | 3.043E-04 | 2.0799E-04 | 1.9782E-05 | 0 |
| 6 | -43.555 | -2.402E-03 | 1.2967E-03 | -2.1528E-04 | -1.8139E-04 | -2.3192E-05 | 6.9007E-05 | 0 |
| 7 | -22.4 | -6.5893E-02 | 1.4911E-02 | -4.1874E-03 | 8.7863E-05 | 3.9488E-05 | 7.0827E-05 | 0 |
| 8 | -20.554 | -3.4127E-02 | 2.0251E-03 | 1.8783E-03 | -1.2365E-03 | 2.2451E-04 | 3.2977E-05 | -1.1683E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.19 | mm | 0.15 | printed | tables 25 to 27 of text.md |
| f_element1 | focal length of element 1 in air |  | 4.559 | mm | 0.0365 | printed | tables 25 to 27 of text.md |
| f_element2 | focal length of element 2 in air |  | -3.894 | mm | 0.0312 | printed | tables 25 to 27 of text.md |
| f_element3 | focal length of element 3 in air |  | 7.111 | mm | 0.0569 | printed | tables 25 to 27 of text.md |
| f_element4 | focal length of element 4 in air |  | -8.492 | mm | 0.0679 | printed | tables 25 to 27 of text.md |
| ttl | distance from surface 1 to the image |  | 11.135 | mm | 0.02 | printed | table 25 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 11.323 mm and the patent prints 11.19. The printed focal lengths of
  the single lenses follow from the table, and real rays of the whole field meet near the printed
  image plane, so the numbers of the table are used as they stand.
- Stop: the table marks no stop. The patent prints the ratio of the distance from the stop to
  surface 3 and the total length, 0.191. That puts the stop 0.70 mm behind the vertex of surface 1.
- Half field: calculated from half of the sensor diagonal, 2.62 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
