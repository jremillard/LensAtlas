# Camera lens, 7 elements, 49.265 mm, f/3.6

- lens: US12817152B2/example-4
- source: US12817152B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.265
- f_number: 3.6
- half_field_deg: 28.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 49.265 mm at f/3.6, with a half field of 28.17
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.60506 | 1.01 | 1.6939 / 30.73 | element 1 |
| 2 | 9.44577 | 4.71 | 1.77079 / 50.92 | element 2 |
| 3 | 33.33633 | 4.674 | air |  |
| 4 | infinity | 5.072 | air | stop |
| 5 | -15.67286 | 2.58 | 1.83033 / 38.03 | element 3 |
| 6 | -9.65818 | 1.012 | 1.59521 / 61.34 | element 4 |
| 7 | -16.03265 | 1.009 | air |  |
| 8 | -10.96322 | 1 | 1.79162 / 27.42 | element 5, asphere |
| 9 | -15.69058 | 10.165 | air | asphere |
| 10 | -74.80703 | 2.523 | 1.516 / 64.38 | element 6, asphere |
| 11 | -247.7422 | 2.179 | air | asphere |
| 12 | 2275982.91753 | 2.361 | 1.99999 / 28 | element 7 |
| 13 | -236.43349 | 11.808 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -1.3994655E-04 | 4.6993819E-05 | -3.6728987E-06 | -1.1223301E-07 | 3.1714169E-08 | 2.7960166E-09 | -5.6462516E-11 |
| 9 | 0 | -8.7563548E-05 | 3.5688529E-05 | -2.786647E-06 | 5.3072289E-08 | 1.3863029E-08 | 3.9997495E-10 | -3.2924729E-11 |
| 10 | 0 | -1.0657827E-04 | 1.6758542E-07 | 2.4331604E-08 | 5.6737168E-09 | 9.2505847E-11 | 4.5048857E-12 | 2.5426224E-13 |
| 11 | 0 | -1.0128587E-04 | 7.6152551E-07 | -2.6646639E-09 | 3.2439262E-09 | 2.1223621E-11 | -1.7492312E-12 | -5.1514147E-13 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 8 | -2.1833908E-11 | -2.0950501E-12 | 1.4939997E-13 | 1.1232784E-14 | -3.2390708E-16 | -9.4943616E-17 | -1.216797E-17 |
| 9 | 5.9557974E-12 | 1.4929372E-13 | -4.6893987E-14 | -1.0254233E-14 | -9.0259613E-16 | -2.3520919E-16 | 1.3223329E-17 |
| 10 | 1.6434749E-14 | 1.0485518E-15 | 3.5750337E-17 | -1.7693429E-18 | -5.4225017E-20 | -1.378396E-20 | -8.5710069E-22 |
| 11 | -1.7717187E-14 | -1.8371854E-16 | 9.6381076E-18 | 2.1741685E-18 | 9.3933725E-20 | 4.349976E-21 | -4.3383071E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 8 | -1.3940579E-18 | -2.6937747E-19 | 6.0142854E-20 |
| 9 | 3.3777598E-18 | 2.8588273E-19 | -4.0556735E-20 |
| 10 | -2.9845641E-23 | 1.3345666E-24 | 8.0854336E-26 |
| 11 | -3.1523274E-23 | -1.6024631E-24 | 1.3653E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.265 | mm | 0.197 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.808 | mm | 0.0472 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
