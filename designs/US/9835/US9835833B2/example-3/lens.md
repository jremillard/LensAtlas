# Wide-angle lens, 13 elements, 12.37 mm, f/2.88

- lens: US9835833B2/example-3
- source: US9835833B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 2.88
- half_field_deg: 50.63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 13 elements and 3 aspheric surfaces. The focal length is 12.37 mm at f/2.88, with a half
field of 50.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.63 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.7143 | 2.5 | 1.754999 / 52.32 | element 1 |
| 2 | 16.1037 | 9 | air |  |
| 3 | 31.0923 | 2.2 | 1.517598 / 63.5 | element 2, asphere |
| 4 | 13.8073 | 5.26 | air |  |
| 5 | -134.5897 | 8.01 | 1.804 / 46.58 | element 3 |
| 6 | -25.215 | 2 | 1.622992 / 58.16 | element 4 |
| 7 | -145.5613 | 0.2 | air |  |
| 8 | 18.3105 | 1.5 | 1.58913 / 61.14 | element 5 |
| 9 | 10.6071 | 4.37 | air |  |
| 10 | 22.42 | 7.12 | 1.903658 / 31.32 | element 6 |
| 11 | -10.2041 | 1.03 | 1.8 / 29.84 | element 7 |
| 12 | 44.1983 | 1.75 | air |  |
| 13 | infinity | 3.5 | air | stop |
| 14 | 62.7009 | 2.01 | 1.749505 / 35.33 | element 8 |
| 15 | 11.6327 | 7 | 1.496999 / 81.54 | element 9 |
| 16 | -33.153 | 2.5 | air |  |
| 17 | 34.9917 | 7 | 1.592824 / 68.63 | element 10 |
| 18 | -19.5901 | 4.54 | air |  |
| 19 | -29.6198 | 2.5 | 1.8061 / 40.4 | element 11, asphere |
| 20 | -35.3608 | 1.5 | air | asphere |
| 21 | -536.176 | 1.51 | 1.903658 / 31.32 | element 12 |
| 22 | 27.7775 | 5 | 1.496999 / 81.54 | element 13 |
| 23 | -67.4928 | 11.11 | air |  |
| 24 | infinity | 1.22 | 1.516798 / 64.2 |  |
| 25 | infinity | 1.005171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.39915353 | -1.1693557E-04 | 1.2394327E-04 | -4.0718928E-05 | 1.1208848E-05 | -1.7227065E-06 | 1.2143775E-07 | 1.2268516E-10 |
| 19 | -0.93103824 | 5.0277633E-04 | -1.3932002E-04 | -1.4374781E-05 | 1.9281589E-05 | -6.0502942E-06 | 1.3637186E-06 | -2.7271848E-07 |
| 20 | 0.6993082 | 5.8153836E-04 | -1.4179526E-04 | 1.0401592E-05 | 1.0057238E-05 | -2.5051159E-06 | 1.4854913E-07 | 7.1255346E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.0223067E-11 | -7.2344725E-11 | 1.3194709E-12 | 8.4996329E-13 | 1.2180683E-15 | -1.007053E-14 | 4.0232003E-16 |
| 19 | 3.6446851E-08 | -1.5185382E-09 | -1.3419985E-10 | -1.1449942E-11 | 3.9571552E-12 | 1.5637021E-13 | -6.5260686E-14 |
| 20 | 2.2722285E-09 | -5.2736374E-10 | -8.3137171E-12 | 5.842632E-12 | -3.4409453E-13 | 4.0684691E-14 | -4.6741318E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.2830536E-17 | -3.3523161E-19 | -1.2653441E-19 | 4.5316098E-21 |
| 19 | 1.5199458E-15 | 4.2204787E-16 | -3.3053044E-17 | 7.3141862E-19 |
| 20 | -1.4194107E-16 | 5.0748872E-17 | -2.6611733E-18 | 3.9831975E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
