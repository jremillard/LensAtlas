# Camera lens, 6 elements, 1.36 mm, f/2.0

- lens: US8902516B2/example-14
- source: US8902516B2
- example: Example 14, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.36
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.36 mm at f/2.0.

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
| 1 | 19.5408 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.6528 | 2.34575 | air |  |
| 3 | -12.1993 | 1.04005 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 2.2827 | 1.15665 | air | asphere |
| 5 | 3.4648 | 2.32737 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 7.4016 | 0.5844 | air | asphere |
| 7 | infinity | 0.50011 | air | stop |
| 8 | 6.4935 | 2.48664 | 1.755 / 52.3 | element 4 |
| 9 | -3.3707 | 0.2 | air |  |
| 10 | -4.2419 | 0.80001 | 1.9229 / 18.9 | element 5 |
| 11 | -30.367 | 0.15 | air |  |
| 12 | 6.9227 | 2.41814 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.3036 | 0.15 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.39381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.8301292E-02 | -1.3020555E-03 | -1.2466622E-03 | -2.9505889E-04 | -3.1002177E-05 | 3.7482005E-06 | 3.0486299E-06 |
| 4 | -1.0 | 8.1476528E-02 | -3.026584E-02 | 2.3371804E-02 | 9.9953925E-03 | 3.7272084E-04 | -1.1833138E-03 | -7.1648427E-04 |
| 5 | -1.0 | 5.4458849E-03 | 2.2404489E-02 | 3.0300218E-03 | 1.864204E-03 | 5.2000539E-04 | -3.2335663E-04 | -2.5236837E-04 |
| 6 | -1.0 | 5.3186943E-03 | 2.0389408E-02 | 8.3951141E-03 | -1.6262039E-02 | 1.6576462E-02 | 2.1866804E-02 | -1.5067169E-03 |
| 12 | -1.0 | 7.2131851E-03 | -6.9864812E-03 | 5.9346404E-04 | 4.9420028E-04 | 1.0756043E-04 | 1.0852771E-05 | -1.0320116E-06 |
| 13 | -1.0 | 1.3649383E-03 | 1.5911569E-02 | -1.5122789E-03 | -7.3084818E-04 | 2.15851E-05 | 9.576804E-05 | 3.4894164E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0406199E-06 | 2.4297599E-07 | 3.337134E-08 | -4.4381748E-09 | -4.3125566E-09 | -1.6231903E-09 | -3.6930741E-10 |
| 4 | -2.8879131E-04 | -8.3142149E-05 | -1.0694879E-05 | 6.6259263E-06 | 6.5606052E-06 | 3.3576507E-06 | 1.1447504E-06 |
| 5 | -3.0495498E-05 | 4.8987603E-05 | 3.1759224E-05 | 8.1309274E-06 | -2.0822846E-06 | -3.4210113E-06 | -1.95287E-06 |
| 6 | -2.1018727E-02 | -1.8201761E-02 | 1.331981E-02 | -1.7854956E-02 | 8.4430365E-02 | -7.2822713E-02 | -3.4045007E-02 |
| 12 | -8.9658128E-07 | -4.3334361E-07 | -2.315627E-07 | -1.5786055E-07 | -6.7029221E-08 | -1.487114E-08 | 4.839378E-09 |
| 13 | 6.6447647E-06 | -1.3189784E-06 | -1.3165378E-06 | -4.5225576E-07 | -2.041383E-08 | 8.283922E-08 | 6.5138606E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.3379546E-11 | 3.569623E-11 | 7.0313334E-12 | -1.0661587E-12 |
| 4 | 1.2971632E-07 | -1.3457211E-07 | -1.0077472E-07 | 1.5208511E-08 |
| 5 | -4.4839697E-07 | 1.6565839E-07 | 2.2840819E-07 | -3.805732E-08 |
| 6 | 1.2154545E-01 | -1.1009769E-01 | 4.0568157E-02 | -3.6813858E-03 |
| 12 | 8.2033742E-09 | 3.8516774E-09 | -5.2146977E-10 | -5.6827939E-10 |
| 13 | -2.4317763E-08 | 9.7452517E-09 | -6.1738542E-09 | 8.7715077E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.006 | printed | lens table of Example 14 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.17 | mm | 0.0654 | printed | lens table of Example 14 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.51 | mm | 0.0281 | printed | lens table of Example 14 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.42 | mm | 0.0434 | printed | lens table of Example 14 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
