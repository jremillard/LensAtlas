# Camera lens, 10 elements, 23.479 mm, f/2.06

- lens: US10416410B2/example-3
- source: US10416410B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.479
- f_number: 2.06
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 23.479 mm at f/2.06, with a half field of
31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.80935 | 1.221 | 1.5168 / 64.2 | element 1 |
| 2 | 13.86141 | 11.662 | air |  |
| 3 | 28.2316 | 4.535 | 1.883 / 40.76 | element 2 |
| 4 | -19.91396 | 1.539 | 1.68893 / 31.07 | element 3 |
| 5 | 115.8229 | 3.849 | air |  |
| 6 | infinity | 3.864 | air | stop |
| 7 | -37.46229 | 1.652 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 101.98958 | 0.375 | air | asphere |
| 9 | infinity | 4.363 | 1.816 / 46.62 | element 5 |
| 10 | -10.97737 | 0.91 | 1.68893 / 31.07 | element 6 |
| 11 | 409.90086 | 3.817 | 1.883 / 40.76 | element 7 |
| 12 | -15.8897 | 2.873 | air |  |
| 13 | -35.66547 | 1.75 | 1.8061 / 40.73 | element 8, asphere |
| 14 | -583.58957 | 5.297 | air | asphere |
| 15 | -137.02433 | 1.01 | 1.78472 / 25.68 | element 9 |
| 16 | 39.76966 | 3.063 | 1.83481 / 42.72 | element 10 |
| 17 | -130.11553 | 10.864 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -5.0859484E-05 | 0 | -7.3150562E-07 | 0 | -7.3366668E-09 | 0 |
| 8 | 0 | 0 | 6.5707117E-05 | 0 | -1.0062069E-07 | 0 | -8.5773005E-09 | 0 |
| 13 | 0 | 5.8445955E-05 | 9.4078976E-05 | 3.3884775E-06 | -1.5580692E-07 | -8.2006928E-09 | -7.9681535E-10 | 8.8678822E-12 |
| 14 | 0 | 5.9413305E-05 | 9.563847E-05 | 3.8722972E-06 | -8.8569918E-08 | -3.3680722E-08 | -1.836859E-09 | 1.0482375E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 1.4752281E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 5.3747108E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 7.3280732E-12 | 1.1154491E-12 | 5.0224221E-14 | -7.8852029E-16 | -5.1217622E-15 | 3.4980616E-16 | -1.089306E-16 |
| 14 | 3.1531137E-11 | 4.5784355E-12 | 3.0147554E-13 | -3.3106384E-14 | -7.9498759E-15 | -1.6711317E-15 | -9.2901449E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 13 | 1.2621754E-17 | 1.1656723E-18 | 1.4904524E-19 | -3.2811996E-20 |
| 14 | 1.4769206E-17 | 3.9796371E-18 | 4.7713118E-19 | -7.9561222E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.479 | mm | 0.0939 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
