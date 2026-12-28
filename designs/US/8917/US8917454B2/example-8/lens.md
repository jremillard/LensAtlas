# Zoom lens, 5 elements, 6.92 to 19.56 mm, f/3.96 to 5.94

- lens: US8917454B2/example-8
- source: US8917454B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.92 to 19.56
- f_number: 3.96 to 5.94
- half_field_deg: 33.12 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 6.92 to 19.56 mm at f/3.96 to 5.94, with a
half field of 33.12 to 11.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 6.92 | 3.96 | 33.125 | 20.33 | 8.1 |
| 2 | 19.56 | 5.94 | 11.85 | 1.41 | 19.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.653 | 1.7 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.3806 | 2.45 | air | asphere |
| 3 | 13.1537 | 2.1 | 1.58364 / 30.3 | element 2 |
| 4 | 31.6078 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 8.2409 | 2.67 | 1.53389 / 56 | element 3, asphere |
| 7 | -14.2284 | 1.41 | air |  |
| 8 | 77.244 | 0.8 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 8.2989 | 2.04 | air | asphere |
| 10 | -23.0224 | 1.34 | 1.58913 / 61.1 | element 5, asphere |
| 11 | -8.4063 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 4.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.4050529 | 1.662888E-03 | -4.2100664E-04 | 1.6475991E-04 | 3.5785666E-05 | -1.7642403E-05 | -1.6855105E-06 | 7.6645902E-07 |
| 2 | -0.7304449 | 1.477935E-03 | 9.8292456E-04 | -5.3978142E-04 | 3.9787588E-04 | -7.7951201E-05 | -2.4137627E-06 | 7.2965976E-07 |
| 4 | -0.7315294 | -1.4837013E-04 | -5.6177095E-04 | 2.7863028E-04 | -1.2773099E-04 | 8.6884677E-06 | 3.9476644E-06 | -2.7075149E-07 |
| 6 | -6.8766702 | -8.7397506E-04 | 2.8383604E-03 | -1.3072333E-03 | 2.7826944E-04 | 3.6328143E-05 | -7.9576196E-06 | -9.9610375E-06 |
| 8 | -9.5183759 | 5.976064E-04 | -1.6739549E-03 | 1.2789514E-03 | -4.2123552E-04 | -1.2998849E-04 | 1.7980115E-05 | 3.916318E-05 |
| 9 | -2.1117759 | 1.3955682E-04 | 6.6924237E-04 | 4.1350513E-04 | -4.9795448E-04 | -4.1384977E-05 | 2.9921492E-05 | 1.9148945E-05 |
| 10 | -2.1146718 | 1.0084401E-03 | 4.9125931E-04 | -1.6272755E-04 | -2.5316441E-05 | -2.7576484E-05 | -1.3031535E-05 | -9.9817777E-07 |
| 11 | -3.181408 | 9.3223119E-04 | -7.0431249E-04 | 7.8965144E-05 | -1.6754097E-05 | -2.7653093E-05 | -5.0026142E-06 | 2.4893074E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.3363698E-08 | -1.8215668E-08 | 1.1650664E-09 |
| 2 | 7.7374343E-08 | 2.0477469E-08 | -4.2421982E-09 |
| 4 | -4.5563847E-08 | -1.0888842E-08 | 2.0378314E-09 |
| 6 | 2.2972963E-06 | 0 | 0 |
| 8 | -8.3255838E-06 | 0 | 0 |
| 9 | -2.3754123E-06 | 0 | 0 |
| 10 | 5.1313893E-06 | 0 | 0 |
| 11 | 1.4055674E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.92 | mm | 0.0277 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 19.56 | mm | 0.0782 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
