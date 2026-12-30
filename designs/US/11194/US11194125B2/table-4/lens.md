# Miniature camera lens, 3 elements, 3.97 mm

- lens: US11194125B2/table-4
- source: US11194125B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.97 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: 0.4527 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9750 | 0.6147 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.1253 | 0.7123 | air | asphere |
| 3 | -2.3178 | 0.24 | 1.62 / 23.5 | element 2, asphere |
| 4 | infinity | 0.6034 | air | asphere |
| 5 | -5.6195 | 0.3126 | 1.53 / 55.8 | element 3, asphere |
| 6 | infinity | 0.4075 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1722 | 1.013E-02 | 3.1592E-02 | -5.9786E-02 | 5.8256E-02 | 1.3141E+00 | -6.1681E+00 | 1.2893E+01 | -1.3136E+01 | 5.4189E+00 |
| 2 | 10.4413 | 1.4527E-02 | -8.1497E-02 | 7.928E-01 | -5.0532E+00 | 1.9699E+01 | -4.8443E+01 | 7.3027E+01 | -6.1545E+01 | 2.2386E+01 |
| 3 | -94.1421 | -8.232E-01 | 7.6169E+00 | -8.2851E+01 | 7.2191E+02 | -4.7303E+03 | 2.0741E+04 | -5.586E+04 | 8.092E+04 | -4.594E+04 |
| 4 | -99 | 4.6484E-01 | 6.8695E-01 | -1.6727E+01 | 1.9414E+02 | -1.4766E+03 | 7.1504E+03 | -2.121E+04 | 3.5033E+04 | -2.4621E+04 |
| 5 | -34.0553 | 3.7363E-02 | -1.689E-01 | 1.5377E+00 | -7.3089E+00 | 2.1522E+01 | -3.8487E+01 | 4.0585E+01 | -2.316E+01 | 5.5097E+00 |
| 6 | -99 | -5.214E-02 | -1.5707E-01 | 7.3896E-01 | -2.5958E+00 | 5.6549E+00 | -7.3791E+00 | 5.5833E+00 | -2.2318E+00 | 3.6138E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0405 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (3.936 mm) can differ a little from the printed one.
- Three terms are printed without their minus sign: A14 of surface 2 (4.8443E+01), A12 of surface 3
  (4.7303E+03) and A20 of surface 3 (4.5940E+04). As printed the rays do not meet; with these they
  meet within about 10 micrometers inside 85 percent of the aperture.
