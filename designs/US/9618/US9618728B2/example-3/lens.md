# Camera lens, 13 elements, 51.52 mm, f/2.86

- lens: US9618728B2/example-3
- source: US9618728B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.52
- f_number: 2.86
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 51.52 mm at f/2.86, with a half field
of 15.9 degrees.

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
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 375.2254 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 23.3466 | 6.5 | 1.59522 / 67.74 | element 2 |
| 3 | -59.022 | 0.1 | air |  |
| 4 | 24.8839 | 4.08 | 1.80139 / 45.45 | element 3, asphere |
| 5 | -326.0736 | 1.6 | air |  |
| 6 | -78.7848 | 1.1 | 1.8061 / 40.73 | element 4 |
| 7 | 20 | 2.44 | air | asphere |
| 8 | -47.5574 | 0.94 | 1.51742 / 52.43 | element 5 |
| 9 | 36.2908 | 2.3 | 1.95906 / 17.47 | element 6 |
| 10 | 203.5816 | 9 | air |  |
| 11 | 799.6875 | 3.15 | 1.92286 / 20.88 | element 7 |
| 12 | -45.9662 | 2.87 | air |  |
| 13 | infinity | 13.74 | air | stop |
| 14 | 213.1091 | 2.1 | 1.6968 / 55.53 | element 8 |
| 15 | -50.7251 | 0.1 | air |  |
| 16 | 112.3316 | 3.78 | 1.72916 / 54.68 | element 9 |
| 17 | -27.653 | 0.95 | 1.80809 / 22.76 | element 10 |
| 18 | 29.9784 | 1.5 | air |  |
| 19 | 35.0475 | 3.32 | 1.91082 / 35.25 | element 11 |
| 20 | -95.51 | 1.7 | air |  |
| 21 | -74.9946 | 1 | 1.62588 / 35.7 | element 12 |
| 22 | 42.5944 | 2.8 | air |  |
| 23 | -26.0464 | 2 | 1.54814 / 45.79 | element 13 |
| 24 | -27.02 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 24.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.62821627 | -1.7637048E-05 | 6.516786E-06 | -8.1435E-07 | 3.0593328E-08 | 1.6007133E-09 | -1.3524488E-11 | 9.9873108E-12 |
| 7 | -0.17890874 | -4.2940231E-05 | 1.1385319E-05 | -3.6643862E-06 | 1.2945255E-07 | 2.7952458E-08 | -1.4141157E-09 | -2.9480815E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | -1.1358488E-14 | -2.4655584E-13 | -7.3640883E-15 | -2.0534193E-15 | 1.6500754E-16 | 7.2270563E-17 | -5.2359779E-18 |
| 7 | -1.011681E-11 | 6.5937178E-12 | -3.5391243E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.52 | mm | 0.206 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
