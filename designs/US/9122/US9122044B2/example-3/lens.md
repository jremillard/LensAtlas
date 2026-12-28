# Zoom lens, 13 elements, 16.51 to 47.56 mm, f/3.72 to 5.88

- lens: US9122044B2/example-3
- source: US9122044B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.51 to 47.56
- f_number: 3.72 to 5.88
- half_field_deg: 44.7 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 16.51 to 47.56 mm at f/3.72 to 5.88, with a
half field of 44.7 to 16.1 degrees. The table gives 3 positions.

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
| 1 | 16.51 | 3.72 | 44.7 | 0.6 | 14.59 | 4.19 | 2.7 | 2.395354 |
| 2 | 28.02 | 4.59 | 26.6 | 12.5 | 7.91 | 3.33 | 13.08 | 2.398521 |
| 3 | 47.56 | 5.88 | 16.1 | 24.46 | 3.32 | 3.99 | 25.83 | 2.393051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5783 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 41.2501 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 282.4552 | d3 | air |  |
| 4 | 125.0032 | 1 | 1.79952 / 42.22 | element 3 |
| 5 | 10.1 | 5 | air |  |
| 6 | -90.9225 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 31.0796 | 1 | air | asphere |
| 8 | 21.5693 | 2.3 | 1.92286 / 18.9 | element 5 |
| 9 | 83.5335 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 13.1073 | 3.3 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 56.5788 | 1.39 | air | asphere |
| 13 | infinity | 0.71 | 1.82 / 30.04 | element 7 |
| 14 | 12.0002 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -11.8769 | 2.35 | air |  |
| 16 | -27.456 | 1 | 1.52 / 61.58 | element 9, asphere |
| 17 | 38.0004 | d17 | air | asphere |
| 18 | 44.7479 | 2.7 | 1.82001 / 46 | element 10 |
| 19 | -42.8808 | 2.8 | air |  |
| 20 | -51.1632 | 0.81 | 1.91999 / 35.85 | element 11 |
| 21 | 18.4604 | 3.85 | 1.65328 / 46.59 | element 12 |
| 22 | -163.1412 | d22 | air |  |
| 23 | 690.9746 | 2.8 | 1.82001 / 29.41 | element 13 |
| 24 | -80.6625 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.47859E-04 | -3.8511548E-04 | 1.2340891E-04 | -1.4512216E-05 | 4.9224626E-08 | 5.3518837E-08 | 2.8922399E-09 |
| 7 | 0 | 2.1293827E-04 | -1.0365716E-04 | 3.8564009E-05 | -2.1298303E-06 | -7.2696706E-07 | 9.2784549E-09 | 8.6442641E-09 |
| 11 | 0 | 1.038182E-04 | 9.2860416E-07 | 4.8081294E-05 | -7.7314559E-06 | -1.7752078E-06 | 9.2532487E-07 | -1.0316617E-07 |
| 12 | 0 | 1.2113318E-04 | 2.4221227E-04 | -4.4443486E-05 | 2.9023972E-05 | -5.7680614E-06 | 2.7110882E-07 | -7.544401E-09 |
| 16 | 0 | 2.2290873E-04 | 1.8292345E-04 | -2.1345397E-05 | 6.6217683E-07 | 5.2310995E-08 | 6.7350078E-10 | -8.7617762E-11 |
| 17 | 0 | 4.6872091E-04 | 1.1372783E-04 | -1.6205183E-05 | 8.8563646E-07 | -9.0066027E-09 | -4.082077E-10 | 1.6847526E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.8957464E-11 | -1.9206809E-11 | -1.6348369E-12 | -3.3429455E-14 | -3.9515096E-15 | -9.1699908E-16 | -7.5966032E-17 |
| 7 | 6.6011495E-10 | -2.5525493E-11 | -1.1352522E-11 | -1.2247058E-12 | -1.3071678E-14 | 1.2100724E-14 | 1.9911078E-15 |
| 11 | 2.4425214E-09 | -9.8916429E-10 | 1.3256142E-11 | 3.1494408E-11 | 3.7348836E-12 | -3.3468939E-13 | -7.6643602E-14 |
| 12 | 1.9721811E-08 | -3.2064288E-10 | -4.9623176E-10 | -7.1902252E-11 | 7.3125974E-12 | 6.0575799E-12 | -8.0617308E-13 |
| 16 | -1.8942134E-11 | -3.2360604E-12 | -6.0826403E-13 | -1.082073E-13 | 1.5610409E-15 | -3.4749193E-15 | 1.6660313E-15 |
| 17 | -2.8907405E-13 | -6.4367525E-13 | -2.577815E-13 | -5.8465844E-14 | -1.968033E-14 | -2.0261786E-15 | -1.1052586E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6190291E-17 | 5.6101218E-18 | 6.4367634E-19 | -6.7743491E-20 |
| 7 | 1.0141975E-16 | -1.7212489E-17 | -3.0594651E-18 | 2.2981883E-19 |
| 11 | -1.5163312E-14 | 2.1727072E-16 | 5.9839667E-16 | -4.2061157E-17 |
| 12 | -1.7690125E-14 | -1.1384313E-15 | 1.3698153E-15 | -8.3488036E-17 |
| 16 | 8.9433027E-16 | 1.2976631E-16 | -7.9414254E-18 | 9.1426388E-18 |
| 17 | 2.6566406E-16 | 1.355514E-16 | 4.7565782E-18 | -4.1234085E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.51 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28.02 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 47.56 | mm | 0.19 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
