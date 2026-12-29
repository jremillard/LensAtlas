# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-25
- source: US9507127B2
- example: Example 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 1.5
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.89 mm.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8595 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.5611 | 2.2 | air |  |
| 3 | -543.6043 | 3.3 | 1.9037 / 31.3 | element 2 |
| 4 | -11.0351 | 0.3 | air |  |
| 5 | 23.3135 | 3.45 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -11.0641 | 0.2 | air | asphere |
| 7 | infinity | 0.7498 | air | stop |
| 8 | -8.2607 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 13.9037 | 0.6 | air | asphere |
| 10 | 201.407 | 3 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -5.7446 | 0.1072 | air | asphere |
| 12 | 5.8682 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -13.9555 | 1.1892 | air |  |
| 14 | -5.6218 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.93081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.7516011E-04 | -7.5689107E-04 | 7.3787891E-05 | -1.6934826E-05 | -7.3632864E-06 | 2.4171049E-06 | 0 |
| 6 | 0 | -9.5424232E-04 | 7.855948E-04 | -4.0253783E-04 | -6.8603869E-05 | -1.7203147E-05 | 8.0424156E-06 | 0 |
| 8 | 0 | -5.7534493E-05 | 3.6061283E-03 | -8.4561334E-04 | -4.1124628E-05 | -4.5785791E-05 | -2.7378302E-05 | 8.2777428E-06 |
| 9 | 0 | 5.1068479E-04 | 7.8521547E-05 | 7.2023583E-04 | 1.2133876E-05 | 4.0251759E-05 | -5.2569674E-06 | 0 |
| 10 | 0 | 2.0387372E-03 | -4.9927201E-03 | 2.4212999E-03 | -9.4764774E-04 | 5.9440378E-04 | -1.37724E-04 | 1.4818485E-05 |
| 11 | 0 | 4.5682005E-03 | -8.6473971E-03 | 5.6616035E-03 | -9.1251068E-04 | -6.9092561E-04 | 2.3036896E-04 | 6.4552659E-05 |
| 14 | -2.3117516 | -3.4185577E-04 | -2.0424027E-03 | -5.7604622E-04 | 1.7293141E-04 | 0 | 0 | 0 |

| surface | A10 | A11 |
|---|---|---|
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.0312603E-06 | -7.6678314E-09 |
| 11 | -3.8686524E-05 | 4.7752614E-06 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
