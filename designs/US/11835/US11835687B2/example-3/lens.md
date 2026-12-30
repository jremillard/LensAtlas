# Miniature camera lens, 6 elements, 4.2 mm, f/1.8

- lens: US11835687B2/example-3
- source: US11835687B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.8
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 4.2 mm at f/1.8, with a half field of 39.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.348485 | air | stop |
| 2 | 2.0094740359 | 0.581756 | 1.544503 / 55.98 | element 1, asphere |
| 3 | 5.8725697594 | 0.267292 | air | asphere |
| 4 | 3.2896675514 | 0.248649 | 1.661172 / 20.37 | element 2, asphere |
| 5 | 2.2329735534 | 0.299627 | air | asphere |
| 6 | 6.3112570940 | 0.65093 | 1.544503 / 55.98 | element 3, asphere |
| 7 | -4.5672785225 | 0.236208 | air | asphere |
| 8 | -1.4676797926 | 0.47266 | 1.614220 / 25.58 | element 4, asphere |
| 9 | -2.2065584324 | 0.105027 | air | asphere |
| 10 | 2.0991562331 | 0.528446 | 1.544503 / 55.98 | element 5, asphere |
| 11 | 2.0384048951 | 0.312116 | air | asphere |
| 12 | 1.3651903760 | 0.496598 | 1.534809 / 55.66 | element 6, asphere |
| 13 | 1.1921494944 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.563000 / 51.30 | filter or cover glass |
| 15 | infinity | 0.852573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.250831E-03 | 3.412558E-02 | -7.928455E-02 | 1.205479E-01 | -1.133149E-01 | 5.931944E-02 | -1.358122E-02 |
| 3 | 6 | -4.756115E-02 | -2.869608E-02 | 1.79571E-01 | -3.343517E-01 | 3.138071E-01 | -1.512313E-01 | 2.846696E-02 |
| 4 | -5.7 | -1.939115E-01 | 1.135272E-01 | -1.939973E-02 | -5.069967E-02 | 7.392736E-02 | -4.971009E-02 | 1.240675E-02 |
| 5 | -2.666846 | -1.631997E-01 | 8.228227E-02 | 6.596435E-02 | -1.703406E-01 | 1.648079E-01 | -8.223562E-02 | 1.65131E-02 |
| 6 | -2.334299 | -3.200503E-02 | -2.029252E-03 | 1.5581E-02 | -7.997239E-02 | 1.062212E-01 | -6.94683E-02 | 1.708493E-02 |
| 7 | 6.408878 | -9.753019E-02 | 1.918047E-01 | -2.341745E-01 | 1.646761E-01 | -6.385484E-02 | 8.268844E-03 | 1.076993E-03 |
| 8 | -0.9480977 | -1.096522E-01 | 3.753654E-01 | -4.673874E-01 | 3.693427E-01 | -1.772271E-01 | 4.776811E-02 | -5.593317E-03 |
| 9 | 0.01579354 | -1.491043E-01 | 2.916976E-01 | -2.788941E-01 | 1.719661E-01 | -6.247923E-02 | 1.249695E-02 | -1.076565E-03 |
| 10 | -3.167669 | -7.887234E-02 | 4.804909E-02 | -4.227938E-02 | 1.451086E-02 | -9.948002E-04 | -6.283015E-04 | 1.12088E-04 |
| 11 | -0.2864773 | -9.498601E-02 | 4.868364E-02 | -4.06578E-02 | 1.813905E-02 | -4.690709E-03 | 6.471487E-04 | -3.656809E-05 |
| 12 | -2.716815 | -2.942936E-01 | 1.912159E-01 | -8.617938E-02 | 2.315612E-02 | -3.488931E-03 | 2.743643E-04 | -8.80347E-06 |
| 13 | -3.744569 | -1.644407E-01 | 9.461216E-02 | -3.975326E-02 | 1.011753E-02 | -1.459027E-03 | 1.096101E-04 | -3.326714E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Field: the patent also prints the image height 3.53 mm.
