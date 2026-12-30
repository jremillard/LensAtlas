# Camera lens, 6 elements, 1.36 mm, f/2.0

- lens: US8902516B2/example-8
- source: US8902516B2
- example: Example 8, in text.md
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6165 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.335 | 2.40281 | air |  |
| 3 | -11.6217 | 1.04439 | 1.5316 / 55.1 | element 2, asphere |
| 4 | 2.0105 | 1.12841 | air | asphere |
| 5 | 3.4002 | 2.7 | 1.614 / 25.5 | element 3, asphere |
| 6 | 12.6334 | 0.34626 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.2806 | 2.65027 | 1.6935 / 53.2 | element 4 |
| 9 | -3.0691 | 0.2 | air |  |
| 10 | -4.3064 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | 176.873 | 0.15 | air |  |
| 12 | 5.3872 | 2.64198 | 1.5316 / 55.1 | element 6, asphere |
| 13 | -2.3075 | 2 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.519673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.7031111E-02 | -1.4861272E-03 | -1.3560185E-03 | -2.9011136E-04 | -2.8710092E-05 | 4.3634779E-06 | 3.1745098E-06 |
| 4 | -1.0 | 7.8448468E-02 | -2.927876E-02 | 2.3649E-02 | 9.9199619E-03 | 2.7058858E-04 | -1.2466776E-03 | -7.4786239E-04 |
| 5 | -1.0 | 2.3280998E-04 | 2.1984603E-02 | 2.9015955E-03 | 1.8431919E-03 | 4.9400076E-04 | -3.4990523E-04 | -2.6978555E-04 |
| 6 | -1.0 | -5.2097728E-04 | 1.7918477E-02 | 1.079681E-02 | -1.6945857E-02 | 1.4549219E-02 | 2.0580418E-02 | -1.6586591E-03 |
| 12 | -1.0 | 2.3095486E-03 | -7.5584884E-03 | 5.802242E-04 | 5.0979171E-04 | 1.1351559E-04 | 1.1939126E-05 | -8.9233239E-07 |
| 13 | -1.0 | -2.4823911E-03 | 1.5173109E-02 | -1.725959E-03 | -7.9301496E-04 | 8.6701313E-06 | 9.3965857E-05 | 3.4624699E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0615327E-06 | 2.3823933E-07 | 2.9913863E-08 | -5.9648799E-09 | -4.7758941E-09 | -1.7546707E-09 | -3.9637625E-10 |
| 4 | -3.023665E-04 | -8.8341253E-05 | -1.2380826E-05 | 6.2335752E-06 | 6.5617557E-06 | 3.4337729E-06 | 1.2053981E-06 |
| 5 | -3.7579211E-05 | 4.695347E-05 | 3.1576079E-05 | 8.3241877E-06 | -1.9815614E-06 | -3.407529E-06 | -1.987432E-06 |
| 6 | -2.0859746E-02 | -1.7854642E-02 | 1.3540241E-02 | -1.7391205E-02 | 8.4603686E-02 | -7.314058E-02 | -3.4009526E-02 |
| 12 | -8.903589E-07 | -4.6554419E-07 | -2.5825374E-07 | -1.6627289E-07 | -7.0225208E-08 | -1.567885E-08 | 4.8039852E-09 |
| 13 | 6.5160932E-06 | -1.4196877E-06 | -1.3768332E-06 | -4.8303174E-07 | -3.3615852E-08 | 7.7699772E-08 | 6.3253749E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.675695E-11 | 3.6379286E-11 | 8.3203681E-12 | -7.0525857E-13 |
| 4 | 1.652375E-07 | -1.1767163E-07 | -9.3527664E-08 | 1.6096763E-08 |
| 5 | -4.7863666E-07 | 1.4462068E-07 | 2.2098831E-07 | -3.5237048E-08 |
| 6 | 1.2171736E-01 | -1.1033733E-01 | 4.0418184E-02 | -3.7982289E-03 |
| 12 | 8.3379833E-09 | 4.0062008E-09 | -4.3367894E-10 | -5.2634625E-10 |
| 13 | -2.2957596E-08 | 9.6126126E-09 | -5.8352927E-09 | 9.2242241E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.57 | mm | 0.0606 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.14 | mm | 0.0251 | printed | lens table of Example 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.55 | mm | 0.0364 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.8 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
