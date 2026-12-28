# Camera lens, 11 elements, 30.92 mm, f/2.89

- lens: US10996445B2/example-2
- source: US10996445B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.92
- f_number: 2.89
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 30.92 mm at f/2.89, with a half field of
43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.21544 | 2.4 | 1.95906 / 17.47 | element 1 |
| 2 | 22.48267 | 6.08 | air |  |
| 3 | 68.12574 | 2.4 | 1.43875 / 94.66 | element 2 |
| 4 | 23.61816 | 2.5 | air |  |
| 5 | 30.54618 | 4.38 | 1.51633 / 64.06 | element 3, asphere |
| 6 | 26.32893 | 6.8 | air | asphere |
| 7 | 53.39407 | 6.75 | 2.00272 / 19.32 | element 4 |
| 8 | 601.46536 | 3.98 | air |  |
| 9 | -61.43212 | 3.16 | 1.51601 / 52 | element 5 |
| 10 | 31.70612 | 5.4 | 1.84986 / 43.01 | element 6 |
| 11 | -53.51531 | 4.74 | air |  |
| 12 | infinity | 9.3 | air | stop |
| 13 | -21.51854 | 2.4 | 1.78208 / 31.34 | element 7 |
| 14 | 40.16636 | 6.01 | 1.6294 / 60.02 | element 8 |
| 15 | -26.48334 | 0.3 | air |  |
| 16 | 52.0399 | 8.5 | 1.656 / 58.7 | element 9, asphere |
| 17 | -31.43384 | 1.89 | air | asphere |
| 18 | -171.32717 | 3.03 | 1.88105 / 39.9 | element 10 |
| 19 | 28.05098 | 8.91 | 1.53775 / 74.7 | element 11 |
| 20 | -124.02658 | 37.098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.9014797E-05 | -5.9421072E-07 | 4.9684173E-08 | 2.5214329E-10 | -1.1686112E-10 | -5.5848781E-12 | 2.911829E-13 |
| 6 | 0 | 7.6176496E-06 | 9.8018206E-07 | -9.7914281E-08 | 2.4319357E-09 | 5.9389584E-11 | -8.1924273E-13 | -1.2178521E-13 |
| 16 | 0 | -2.6466641E-06 | -8.0409416E-08 | -8.537192E-09 | 3.6787058E-09 | -1.7231605E-10 | -7.9807095E-12 | 9.9131597E-13 |
| 17 | 0 | 1.3551722E-05 | -1.4015593E-06 | 1.8724574E-07 | -9.3290472E-09 | -3.4673335E-10 | 6.0143505E-11 | -1.1889684E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | 2.16507E-14 | 7.066404E-16 | 4.8286888E-17 | -1.7384363E-18 | -5.9889227E-19 | 2.200979E-20 | -6.2820794E-22 |
| 6 | -1.1220021E-14 | 1.016524E-15 | 7.1409136E-17 | 7.7942779E-18 | -1.4749388E-19 | -2.5113238E-20 | -1.1579122E-21 |
| 16 | 5.6321148E-15 | -1.1800992E-15 | -7.2313883E-17 | -3.2478263E-18 | -5.96333E-21 | 4.192699E-20 | -1.5866729E-22 |
| 17 | -8.5436952E-14 | 2.9485627E-15 | -5.678055E-17 | 9.1786546E-18 | -9.0264248E-22 | -1.3637548E-20 | -7.5905868E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | -1.5722003E-23 | 2.6111362E-25 | 1.469312E-25 |
| 6 | -1.5212148E-22 | -6.1989434E-24 | 1.2174183E-24 |
| 16 | -3.1350111E-23 | -4.1067009E-24 | 1.8187812E-25 |
| 17 | 1.9868023E-23 | -2.6633728E-24 | 2.5235835E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.92 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.098 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
