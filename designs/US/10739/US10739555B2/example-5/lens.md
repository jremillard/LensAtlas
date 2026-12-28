# Camera lens, 10 elements, 16.45 mm, f/3.57

- lens: US10739555B2/example-5
- source: US10739555B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.45
- f_number: 3.57
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 6 aspheric surfaces. The focal length is 16.45 mm at f/3.57, with a half field of 44.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.877 | 2.05 | 2.001 / 29.13 | element 1 |
| 2 | 11.905 | 6.75 | air |  |
| 3 | -476.708 | 1.5 | 1.53586 / 56.06 | element 2, asphere |
| 4 | 27.069 | 0.5 | air | asphere |
| 5 | 20.726 | 2.12 | 1.95906 / 17.47 | element 3 |
| 6 | 37.252 | 23.99 | air |  |
| 7 | 11.49 | 3.12 | 1.7645 / 49.1 | element 4, asphere |
| 8 | 54.267 | 1.61 | air | asphere |
| 9 | infinity | 0.5 | air | stop |
| 10 | 16.129 | 3.51 | 1.497 / 81.61 | element 5 |
| 11 | -10.147 | 0.75 | 1.8061 / 33.27 | element 6 |
| 12 | 29.173 | 1.12 | air |  |
| 13 | -8.633 | 0.82 | 1.88385 / 37.2 | element 7, asphere |
| 14 | -10.047 | 0.87 | air | asphere |
| 15 | 26.134 | 1.57 | 1.52638 / 60.2 | element 8 |
| 16 | -54.939 | 3.25 | air |  |
| 17 | -46.132 | 0.74 | 1.59551 / 39.22 | element 9 |
| 18 | 36.715 | 4.92 | air |  |
| 19 | 47.127 | 3.12 | 1.95375 / 32.32 | element 10 |
| 20 | infinity | 9.06 | air |  |
| 21 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.247953E-05 | -3.031622E-05 | 8.1777812E-06 | -7.7340575E-07 | 5.462515E-09 | 3.3452881E-09 | 3.1971022E-11 |
| 4 | 0 | -5.1298041E-05 | -1.2965016E-05 | 2.603338E-06 | 1.0770292E-07 | -3.8809505E-08 | -3.7835635E-10 | 2.5368943E-10 |
| 7 | 0 | 7.7147143E-05 | -2.6385146E-05 | 7.7523908E-06 | -4.67347E-07 | -4.4154284E-08 | 6.5528241E-09 | 1.9027167E-09 |
| 8 | 0 | 1.1037934E-04 | -7.1122564E-05 | 2.4506177E-05 | -1.5338888E-06 | -3.3192903E-07 | 2.6004908E-09 | 8.0860435E-09 |
| 13 | 0 | 1.1444595E-03 | 3.5962827E-05 | 1.0123736E-05 | 5.0340715E-06 | -6.8463693E-07 | -3.5821916E-08 | -2.8368475E-08 |
| 14 | 0 | 1.1919682E-03 | -1.2558675E-04 | 8.8635425E-05 | -1.1365084E-05 | -5.5198713E-07 | 1.0649835E-07 | 3.7195016E-08 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 3 | -1.1589373E-11 | -2.7993715E-12 | 9.9664751E-14 | 1.3558699E-14 | 1.1168514E-15 | -5.8423449E-17 | -3.797176E-18 |
| 4 | 1.2059422E-11 | -1.7620815E-12 | -1.2627438E-13 | 4.0908393E-15 | 9.740115E-16 | 8.2346673E-17 | 1.9525918E-18 |
| 7 | 2.296006E-12 | 8.1500169E-12 | -6.4020028E-12 | -7.4285402E-13 | 2.6483395E-14 | 5.4557374E-15 | 3.1331559E-15 |
| 8 | 1.1450405E-09 | 7.1485033E-11 | -2.2322148E-11 | -7.73617E-12 | -6.2077819E-13 | 6.6666894E-15 | 2.3471469E-14 |
| 13 | 5.437529E-09 | -4.9487739E-10 | 5.8968748E-10 | -1.1217296E-10 | -3.4163229E-11 | 2.7548335E-13 | 1.0592286E-12 |
| 14 | -9.9831982E-11 | 1.480994E-09 | -9.5662707E-11 | -5.6300371E-11 | -2.1563359E-11 | -7.0897114E-12 | -1.5829873E-12 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 3 | -4.2047649E-19 | -2.7055286E-20 | 4.3481825E-21 |
| 4 | -9.9014622E-19 | -1.3344325E-19 | 1.1644509E-20 |
| 7 | 5.8332642E-16 | 1.6786304E-17 | -1.6461745E-17 |
| 8 | 5.7497842E-15 | 7.6310698E-16 | -2.2242802E-16 |
| 13 | 2.8216735E-13 | 6.3675693E-15 | -1.0458495E-14 |
| 14 | 6.7727584E-13 | 2.30455E-13 | -4.4001412E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.45 | mm | 0.0658 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
