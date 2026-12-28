# Zoom lens, 13 elements, 18.71 to 53.88 mm, f/3.66 to 5.66

- lens: US9122044B2/example-4
- source: US9122044B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.71 to 53.88
- f_number: 3.66 to 5.66
- half_field_deg: 39.4 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 18.71 to 53.88 mm at f/3.66 to 5.66, with a
half field of 39.4 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.71 | 3.66 | 39.4 | 0.69 | 13.65 | 4.51 | 2.7 | 2.409196 |
| 2 | 31.75 | 4.57 | 23.6 | 12.93 | 7.94 | 3.44 | 13.75 | 2.403132 |
| 3 | 53.88 | 5.66 | 14.3 | 23.82 | 3.14 | 10.66 | 18.9 | 2.413764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.8897 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 36.6763 | 5.85 | 1.83481 / 42.73 | element 2 |
| 3 | 231.225 | d3 | air |  |
| 4 | 239.5412 | 1 | 1.57255 / 46.66 | element 3 |
| 5 | 9.4329 | 5.4 | air |  |
| 6 | -71.061 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 31.9923 | 0.98 | air | asphere |
| 8 | 18.2993 | 2.5 | 1.92286 / 18.9 | element 5 |
| 9 | 40.0557 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 14.7042 | 3.17 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -18058.4014 | 1.2 | air | asphere |
| 13 | -120.4608 | 0.71 | 1.78806 / 29.89 | element 7 |
| 14 | 12.4887 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -11.2086 | 2.22 | air |  |
| 16 | -27.6939 | 1 | 1.5266 / 50.01 | element 9, asphere |
| 17 | 38.0902 | d17 | air | asphere |
| 18 | 58.9816 | 2 | 1.83481 / 42.73 | element 10 |
| 19 | -520.4819 | 2.53 | air |  |
| 20 | -50 | 0.81 | 1.70119 / 43.87 | element 11 |
| 21 | 18.8358 | 3.45 | 1.55322 / 46.62 | element 12 |
| 22 | -170.742 | d22 | air |  |
| 23 | 219.9085 | 3.5 | 1.82001 / 46 | element 13 |
| 24 | -50.1713 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.1226798E-03 | -3.8564194E-04 | 1.2137631E-04 | -1.4289329E-05 | 5.8213397E-08 | 5.3737431E-08 | 2.8964211E-09 |
| 7 | 0 | 6.7195885E-04 | -1.3185089E-04 | 4.3061483E-05 | -2.2295572E-06 | -7.3238545E-07 | 9.1424682E-09 | 8.6418958E-09 |
| 11 | 0 | 4.5461831E-05 | -5.740702E-06 | 4.5857337E-05 | -7.6292304E-06 | -1.772649E-06 | 9.2537976E-07 | -1.0316027E-07 |
| 12 | 0 | 4.9623662E-05 | 2.2012486E-04 | -4.5625355E-05 | 2.8931764E-05 | -5.7697121E-06 | 2.7104865E-07 | -7.5548144E-09 |
| 16 | 0 | 4.6038381E-04 | 2.4772911E-04 | -1.9987331E-05 | 7.0597078E-07 | 5.2978059E-08 | 6.9343035E-10 | -8.4468838E-11 |
| 17 | 0 | 7.065621E-04 | 2.0257119E-04 | -1.7151278E-05 | 8.358422E-07 | -9.6677392E-09 | -4.1480571E-10 | 1.520359E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.8898657E-11 | -1.9207672E-11 | -1.6351028E-12 | -3.3461424E-14 | -3.9545394E-15 | -9.167553E-16 | -7.5827104E-17 |
| 7 | 6.6011858E-10 | -2.5518338E-11 | -1.1351329E-11 | -1.2245323E-12 | -1.304535E-14 | 1.2104672E-14 | 1.9914221E-15 |
| 11 | 2.4436703E-09 | -9.8892942E-10 | 1.3302531E-11 | 3.1500916E-11 | 3.7358735E-12 | -3.3455455E-13 | -7.6682476E-14 |
| 12 | 1.9719516E-08 | -3.2111779E-10 | -4.9630894E-10 | -7.1913837E-11 | 7.3099972E-12 | 6.0581E-12 | -8.0595718E-13 |
| 16 | -1.8240997E-11 | -3.0868952E-12 | -5.7214547E-13 | -1.0429775E-13 | 3.0278047E-15 | -2.8819991E-15 | 1.6101994E-15 |
| 17 | -3.0816249E-13 | -6.490135E-13 | -2.5725504E-13 | -5.9786563E-14 | -1.9299356E-14 | -1.9539576E-15 | -1.0484936E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6152806E-17 | 5.6170925E-18 | 6.4649293E-19 | -6.7315781E-20 |
| 7 | 1.0146231E-16 | -1.7214886E-17 | -3.0607754E-18 | 2.2936106E-19 |
| 11 | -1.5182109E-14 | 2.1400155E-16 | 5.9772514E-16 | -4.2162123E-17 |
| 12 | -1.7616506E-14 | -1.1096928E-15 | 1.370033E-15 | -8.3154163E-17 |
| 16 | 8.7033055E-16 | 1.3127122E-16 | -8.0137454E-18 | 8.8089521E-18 |
| 17 | 3.2516598E-16 | 1.2992905E-16 | 4.7060246E-18 | -3.8411509E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.71 | mm | 0.0748 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 31.75 | mm | 0.127 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 53.88 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
