# Lithography lens for 157 nm, NA 0.83, table 5

- lens: US6556353B2/table-5
- source: US6556353B2
- example: Tables 5 and 6, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.83
- wavelength_um: 0.15762
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, projection exposure apparatus, and projection exposure method". Lenses
of calcium fluoride and barium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 65.0449 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.166.
- Field: image heights up to 11.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1166.9632 | 13 | 1.5593067 |  |
| 2 | 177.6303051511 | 37.4852 | air | asphere |
| 3 | -110.6154 | 50 | 1.5593067 |  |
| 4 | -379.5865 | 1.0258 | air |  |
| 5 | -974.582878528 | 49.6611 | 1.5593067 | asphere |
| 6 | -192.7764 | 1 | air |  |
| 7 | 1085.7793 | 39.9684 | 1.5593067 |  |
| 8 | -428.5313 | 1 | air |  |
| 9 | 541.8291 | 36.0919 | 1.5593067 |  |
| 10 | -922.7317 | 82.7788 | air |  |
| 11 | 378.2576 | 33.7172 | 1.5593067 |  |
| 12 | -1015.4605 | 1 | air |  |
| 13 | 160 | 45.7237 | 1.5593067 |  |
| 14 | 370.3756 | 7.012 | air |  |
| 15 | 1131.6743 | 14.3093 | 1.5593067 |  |
| 16 | 157.3403192435 | 14.7161 | air | asphere |
| 17 | infinity | 13 | 1.65669 |  |
| 18 | 124.3671 | 42.8662 | air |  |
| 19 | -142.5635 | 50 | 1.5593067 |  |
| 20 | -200 | 6.4821 | air | asphere |
| 21 | -130.293 | 33 | 1.65669 |  |
| 22 | 11238.6244 | 19.2395 | air |  |
| 23 | -146.8338 | 50 | 1.65669 |  |
| 24 | -5818.0478 | 5.6922 | air |  |
| 25 | -1736.2618282837 | 32.0684 | 1.5593067 | asphere |
| 26 | -218.7197 | 1.2053 | air |  |
| 27 | 1161.4214 | 48.7242 | 1.5593067 |  |
| 28 | -263.2865 | 1 | air |  |
| 29 | 2425.7148 | 38.8974 | 1.5593067 |  |
| 30 | -328.5519 | 1 | air |  |
| 31 | -408.1574 | 21.9417 | 1.65669 |  |
| 32 | 299.7816 | 20.2539 | air |  |
| 33 | 321.5454 | 48.791 | 1.5593067 |  |
| 34 | -1094.8316 | 1 | air |  |
| 35 | 340.7458 | 59.0261 | 1.5593067 |  |
| 36 | -461.4745 | 9.0836 | air |  |
| 37 | -332.8659 | 21.9417 | 1.65669 |  |
| 38 | 359.7088 | 1.0583 | air |  |
| 39 | 361.4592 | 53.818 | 1.5593067 |  |
| 40 | -458.2498 | 5 | air |  |
| 41 | infinity | 31.8961 | air | stop |
| 42 | -351.3206 | 22.2238 | 1.65669 |  |
| 43 | 340.5025 | 3.9379 | air |  |
| 44 | 387.1695 | 54.17 | 1.5593067 |  |
| 45 | -384.8732 | 1 | air |  |
| 46 | 302.2703 | 47 | 1.5593067 |  |
| 47 | 1104.796 | 4.6463 | air |  |
| 48 | 212.0535 | 45 | 1.5593067 |  |
| 49 | 388.2518 | 1.7041 | air |  |
| 50 | 146.4795 | 50 | 1.5593067 |  |
| 51 | 703.7693888467 | 5.7202 | air | asphere |
| 52 | 135.5815 | 38.2164 | 1.5593067 |  |
| 53 | 313.9254175993 | 6.8613 | air | asphere |
| 54 | -2622.2061 | 50 | 1.5593067 |  |
| 55 | infinity | 9 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.33458E-07 | 4.51141E-12 | -2.58854E-16 | 1.30846E-20 | -5.20101E-25 | 0 |
| 5 | 0 | -2.4359E-08 | 4.31037E-13 | -1.72011E-17 | 4.5315E-22 | -1.21226E-26 | 0 |
| 16 | 0 | -6.80307E-08 | -3.35778E-12 | -4.5654E-17 | 5.728E-21 | 1.26855E-25 | 0 |
| 20 | 0 | -1.15317E-08 | -1.41463E-12 | -3.08424E-16 | -2.58539E-20 | 6.63253E-25 | 0 |
| 25 | 0 | -3.20249E-08 | 3.63964E-13 | -3.00735E-17 | 4.95364E-22 | -2.3984E-26 | 0 |
| 51 | 0 | 1.07948E-08 | -3.5984E-13 | -1.14407E-18 | 1.14964E-21 | -5.88501E-26 | 0 |
| 53 | 0 | -1.81289E-08 | 2.51586E-12 | -4.0892E-16 | -3.10463E-20 | 2.82402E-24 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.83. The one at the object is
  calculated with the magnification.
- Index: printed in the text, 1.5593067 for calcium fluoride and 1.65669 for barium fluoride at
  157.62 nm.
- Field: the round image field has a diameter of 22.6 mm.
- Aspheres: the curvatures at the axis and the terms are in table 6.
- With NA 0.83 the path difference on the axis is below 0.01 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
