# Miniature camera lens, 5 elements, 3.7375 mm, f/0.9

- lens: US11747600B2/table-11
- source: US11747600B2
- example: Table 7, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7375
- f_number: 0.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.7375 mm
at f/0.9, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 0.9 (focal length divided by entrance pupil diameter).
- Half field: 40 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.639990197 | 1.132 | 1.661 / 20.390 | element 1, asphere |
| 2 | -8.404194369 | 0.292 | air | asphere |
| 3 | infinity | 0.026 | air |  |
| 4 | 5.582903484 | 0.276 | 1.584 / 29.890 | element 2, asphere |
| 5 | 2.474329642 | 0.397 | air | asphere |
| 6 | 5.630788647 | 0.96 | 1.661 / 20.390 | element 3, asphere |
| 7 | -19.74554188 | 0.226 | air | asphere |
| 8 | -2.958448239 | 1.371 | 1.661 / 20.390 | element 4, asphere |
| 9 | -2.036680821 | 0.05 | air | asphere |
| 10 | 2.621058282 | 0.9 | 1.661 / 20.390 | element 5, asphere |
| 11 | 2.022023734 | 0.719 | air | asphere |
| 12 | infinity | 0.215 | 1.517 / 64.13 | filter or cover glass |
| 13 | infinity | 0.6488 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.860456 | -7.54909E-03 | 3.907E-03 | -2.169167E-03 | 6.848064E-04 | -1.215338E-04 | 1.174107E-05 | -4.797204E-07 |
| 2 | -67.41883 | -8.038252E-04 | 9.724105E-04 | 8.740952E-04 | -6.349056E-04 | 1.812762E-04 | -2.342057E-05 | 1.119576E-06 |
| 4 | 2.143984 | -6.189103E-02 | 5.407646E-02 | -4.810557E-02 | 3.097083E-02 | -1.214271E-02 | 2.492343E-03 | -2.075099E-04 |
| 5 | -0.2688272 | -1.035005E-01 | 3.691991E-02 | -1.556006E-02 | 3.277084E-03 | -4.090561E-04 | 7.7615E-05 | -1.206673E-05 |
| 6 | -7.753847 | -8.835968E-03 | -2.408256E-02 | 2.47677E-02 | -2.304949E-02 | 1.062859E-02 | -2.245366E-03 | 1.760683E-04 |
| 7 | -15.74199 | 3.435062E-02 | -9.770166E-04 | -1.154149E-03 | -2.854454E-03 | 1.200497E-03 | -1.755367E-04 | 9.053857E-06 |
| 8 | -2.779203 | 7.156201E-02 | -3.430538E-02 | 2.931102E-02 | -1.654238E-02 | 4.383475E-03 | -5.372325E-04 | 2.502191E-05 |
| 9 | -1.265437 | 3.94829E-02 | -3.057765E-02 | 1.745063E-02 | -6.595221E-03 | 1.508809E-03 | -1.864643E-04 | 9.954648E-06 |
| 10 | -2.5887 | -1.979829E-02 | 1.606013E-02 | -9.004992E-03 | 2.150697E-03 | -2.517956E-04 | 1.413413E-05 | -2.945607E-07 |
| 11 | -5.943835 | -2.376332E-03 | 1.307309E-02 | -8.089183E-03 | 1.886571E-03 | -2.191968E-04 | 1.27656E-05 | -2.986422E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7375 | mm | 0.0149 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints +9.004992E-03 for A8 of surface 10. With it the rays at 20 degrees miss each
  other by more than 1 mm; with the minus sign they meet within 0.03 mm, and the chief ray at 40
  degrees lands at 3.25 mm (printed image height 3.3 mm). The minus sign is used here.
- The table prints 0.75 for the last distance. The printed total length of 7.21294 mm leaves 0.6488,
  and there the rays meet, so this distance is used. The filter is BK_7 in the table, without
  numbers; the usual ones are used.
