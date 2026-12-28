# Wide-angle lens, 7 elements, 2.43 mm, f/2.3

- lens: US9952413B2/example-3
- source: US9952413B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.43 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2703 | 1.5 | 1.62041 / 60.29 | element 1 |
| 2 | 7.3647 | 2.4435 | air |  |
| 3 | 5.6889 | 1 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 1.7208 | 2.5 | air | asphere |
| 5 | 7.4379 | 2 | 1.72825 / 28.46 | element 3 |
| 6 | -28.8448 | 2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -6.5627 | 1.1815 | 1.6336 / 23.61 | element 4, asphere |
| 9 | -62.8548 | 0.2 | air | asphere |
| 10 | 8.3671 | 2.289 | 1.603 / 65.44 | element 5 |
| 11 | -4.537 | 0.2 | air |  |
| 12 | 6.7813 | 2.5 | 1.53112 / 55.3 | element 6, asphere |
| 13 | -3.6273 | 0.2 | air | asphere |
| 14 | -4.2697 | 0.9024 | 2.00178 / 19.32 | element 7, asphere |
| 15 | -11.0611 | 3.0177 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.5993745 | -8.591186E-04 | -2.8833981E-04 | -2.56846E-05 | 4.1298641E-06 | 1.1928632E-06 | 2.2249672E-08 | -2.2210448E-08 |
| 4 | -1.053976116 | -1.2433301E-03 | -4.8292675E-05 | -9.6864425E-06 | -8.8699613E-06 | -1.9275162E-06 | -8.4730013E-08 | -2.6071043E-08 |
| 8 | 9.000008 | 1.8478184E-04 | -2.5829554E-05 | -9.7027597E-05 | 1.807237E-04 | 6.8700504E-05 | -4.3744218E-05 | 3.4279065E-05 |
| 9 | 2.1637325 | 7.3546893E-05 | 1.9980084E-04 | 1.3866345E-04 | 7.1782422E-05 | 1.9875168E-05 | 2.9435508E-05 | 1.0267295E-05 |
| 12 | -0.61606855 | -1.4332845E-04 | -7.5084191E-05 | 2.267769E-05 | 1.1011916E-05 | 2.6876748E-06 | 7.5835579E-07 | 1.6630653E-07 |
| 13 | -2.6370641 | -2.5578649E-05 | 4.9990559E-04 | 1.3268573E-04 | -1.5343916E-05 | -8.0642315E-06 | -1.3199174E-07 | 1.7648513E-07 |
| 14 | -0.15597637 | 1.8182198E-03 | 1.6043954E-04 | 5.8802268E-05 | 1.3904846E-05 | 3.9183129E-06 | -5.3007905E-07 | -1.6489729E-07 |
| 15 | 7.3120529 | 1.8688281E-03 | 6.8037532E-04 | 8.8405854E-05 | -7.184704E-06 | -8.1256152E-06 | 4.4955417E-06 | 1.0110713E-06 |

| surface | A10 |
|---|---|
| 3 | 4.6176137E-12 |
| 4 | -3.290412E-09 |
| 8 | 1.0767822E-04 |
| 9 | 4.5349252E-06 |
| 12 | 7.0067987E-08 |
| 13 | 1.0880466E-08 |
| 14 | -8.7907438E-08 |
| 15 | 7.3809813E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
