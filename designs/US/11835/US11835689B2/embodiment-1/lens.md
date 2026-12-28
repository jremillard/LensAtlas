# Miniature camera lens, 6 elements, 5.952 mm, f/1.9

- lens: US11835689B2/embodiment-1
- source: US11835689B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.952
- f_number: 1.9
- half_field_deg: 41.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 5.952 mm at f/1.9, with a
half field of 41.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.633 | air | stop in the patent, stop |
| 2 | 2.246 | 0.87 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 11.46 | 0.066 | air | 2 in the patent, asphere |
| 4 | 7.749 | 0.3 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.901 | 0.467 | air | 4 in the patent, asphere |
| 6 | 32.016 | 0.302 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 23.936 | 0.462 | air | 6 in the patent, asphere |
| 8 | -22.624 | 0.686 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -70.404 | 0.467 | air | 8 in the patent, asphere |
| 10 | 3.624 | 0.648 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 102.359 | 0.904 | air | 10 in the patent, asphere |
| 12 | 9.133 | 0.688 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.993 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.412 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1297 | 5.1026E-03 | -1.2528E-02 | 3.7348E-02 | -5.3561E-02 | 4.3674E-02 | -2.0618E-02 | 5.3837E-03 |
| 3 | 34.503 | -1.0431E-02 | 6.0865E-03 | 1.1337E-02 | -2.7515E-02 | 3.1395E-02 | -2.1876E-02 | 9.2591E-03 |
| 4 | 11.096 | -1.4738E-02 | -6.678E-04 | 6.7782E-02 | -1.4411E-01 | 1.7182E-01 | -1.2604E-01 | 5.6203E-02 |
| 5 | 5.3184 | -1.2645E-02 | -1.7699E-02 | 1.1355E-01 | -2.6665E-01 | 3.7163E-01 | -3.209E-01 | 1.6842E-01 |
| 6 | -128.21 | -4.5268E-02 | 3.8098E-02 | -9.5143E-02 | 1.2173E-01 | -6.0289E-02 | -2.9136E-02 | 5.3798E-02 |
| 7 | 156.16 | -4.4233E-02 | 4.9967E-02 | -1.231E-01 | 1.9688E-01 | -1.9583E-01 | 1.2307E-01 | -4.6793E-02 |
| 8 | -190.48 | -4.3803E-02 | 1.2207E-02 | -1.8602E-02 | 2.7891E-02 | -2.6619E-02 | 1.4952E-02 | -4.6308E-03 |
| 9 | 67.286 | -7.1029E-02 | 1.5559E-02 | -7.0534E-04 | -6.0925E-03 | 5.9158E-03 | -2.9671E-03 | 8.5448E-04 |
| 10 | 0.38034 | -3.697E-02 | 1.0837E-03 | 3.6694E-03 | -2.8472E-03 | 9.629E-04 | -1.9775E-04 | 2.5656E-05 |
| 11 | -96.406 | -8.7424E-03 | 2.7747E-04 | 2.2933E-03 | -1.4061E-03 | 3.4776E-04 | -4.5099E-05 | 3.2567E-06 |
| 12 | -155.78 | -1.2061E-01 | 3.5661E-02 | -6.1285E-03 | 7.6743E-04 | -7.2022E-05 | 4.8244E-06 | -2.1295E-07 |
| 13 | -8.5424 | -4.8499E-02 | 1.3023E-02 | -2.4449E-03 | 3.1549E-04 | -2.7517E-05 | 1.5644E-06 | -5.4447E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.602E-04 | 2.0307E-05 |
| 3 | -2.1793E-03 | 2.1585E-04 |
| 4 | -1.395E-02 | 1.4749E-03 |
| 5 | -4.9197E-02 | 6.1473E-03 |
| 6 | -2.5978E-02 | 4.399E-03 |
| 7 | 9.7676E-03 | -8.5628E-04 |
| 8 | 7.3215E-04 | -4.6277E-05 |
| 9 | -1.2886E-04 | 7.7736E-06 |
| 10 | -1.8816E-06 | 5.8097E-08 |
| 11 | -1.2451E-07 | 1.9703E-09 |
| 12 | 5.4751E-09 | -6.1653E-11 |
| 13 | 1.0334E-09 | -8.0131E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.952 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.05 deg | 5.264 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
