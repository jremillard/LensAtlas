# Miniature camera lens, 6 elements, 5.5 mm

- lens: US12578554B2/table-9
- source: US12578554B2
- example: Table 7, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5448 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.29.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0830 | 0.8384 | 1.54 / 56.1 | element 1, asphere |
| 2 | 7.3901 | 0.1027 | air | asphere |
| 3 | 13.1650 | 0.252 | 1.67 / 19.2 | element 2, asphere |
| 4 | 6.0006 | 0.4694 | air | asphere |
| 5 | 39.8764 | 0.396 | 1.54 / 56.1 | element 3, asphere |
| 6 | 34.8137 | 0.2411 | air | asphere |
| 7 | 119.0344 | 0.4901 | 1.62 / 25.9 | element 4, asphere |
| 8 | 10.5807 | 0.4546 | air | asphere |
| 9 | 6.5778 | 0.6938 | 1.54 / 56.1 | element 5, asphere |
| 10 | -3.9146 | 0.7021 | air | asphere |
| 11 | 19.6890 | 0.7264 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.8845 | 0.3616 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.6417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0529 | -3.1547E-03 | 4.5705E-02 | -2.7368E-01 | 1.0784E+00 | -2.8641E+00 | 5.2767E+00 | -6.8884E+00 | 6.4507E+00 | -4.3453E+00 | 2.0878E+00 | -6.9869E-01 | 1.5498E-01 | -2.0531E-02 | 1.2338E-03 |
| 2 | 7.912 | -2.6534E-02 | -1.2995E-01 | 1.2163E+00 | -6.407E+00 | 2.2171E+01 | -5.2781E+01 | 8.8894E+01 | -1.075E+02 | 9.3649E+01 | -5.8223E+01 | 2.5186E+01 | -7.1979E+00 | 1.2211E+00 | -9.3069E-02 |
| 3 | 0 | -5.1195E-02 | 1.5435E-01 | -1.1816E+00 | 6.7944E+00 | -2.5107E+01 | 6.2995E+01 | -1.1102E+02 | 1.3983E+02 | -1.2643E+02 | 8.1391E+01 | -3.6397E+01 | 1.0743E+01 | -1.8818E+00 | 1.4812E-01 |
| 4 | 1.9697 | -2.0286E-02 | 1.0914E-01 | -8.1668E-01 | 5.3574E+00 | -2.3851E+01 | 7.4733E+01 | -1.6831E+02 | 2.7474E+02 | -3.2461E+02 | 2.7427E+02 | -1.6129E+02 | 6.2627E+01 | -1.442E+01 | 1.4901E+00 |
| 5 | 0 | -6.669E-02 | 3.3023E-01 | -2.4563E+00 | 1.1763E+01 | -3.8465E+01 | 8.8419E+01 | -1.4588E+02 | 1.7453E+02 | -1.5143E+02 | 9.4165E+01 | -4.0831E+01 | 1.1698E+01 | -1.9856E+00 | 1.508E-01 |
| 6 | 0 | -9.0866E-02 | 2.2545E-01 | -9.8762E-01 | 3.2429E+00 | -7.8504E+00 | 1.3941E+01 | -1.8243E+01 | 1.7577E+01 | -1.2371E+01 | 6.2524E+00 | -2.199E+00 | 5.0859E-01 | -6.9202E-02 | 4.1761E-03 |
| 7 | -98.1121 | -1.4484E-01 | 2.2278E-01 | -7.2517E-01 | 2.0538E+00 | -4.3417E+00 | 6.7075E+00 | -7.6188E+00 | 6.3941E+00 | -3.9565E+00 | 1.7826E+00 | -5.6853E-01 | 1.215E-01 | -1.5584E-02 | 9.0522E-04 |
| 8 | 0.0638 | -1.3474E-01 | 1.276E-01 | -2.0957E-01 | 3.2208E-01 | -3.8631E-01 | 3.4274E-01 | -2.2112E-01 | 1.0275E-01 | -3.3902E-02 | 7.7622E-03 | -1.1865E-03 | 1.1294E-04 | -5.8106E-06 | 1.1167E-07 |
| 9 | 0.6925 | -5.7121E-02 | 3.1742E-02 | -1.9489E-02 | -6.5133E-04 | 1.7697E-02 | -2.0153E-02 | 1.2663E-02 | -5.1851E-03 | 1.4463E-03 | -2.7651E-04 | 3.5617E-05 | -2.9522E-06 | 1.4215E-07 | -3.0222E-09 |
| 10 | 0.1519 | -3.7363E-02 | 2.9525E-02 | -1.1651E-02 | 1.0231E-03 | 2.598E-03 | -1.6711E-03 | 4.8433E-04 | -8.5001E-05 | 1.2836E-05 | -2.3096E-06 | 3.738E-07 | -3.8998E-08 | 2.224E-09 | -5.3004E-11 |
| 11 | 6.2249 | -1.8847E-01 | 8.2177E-02 | -1.8614E-02 | -3.3866E-05 | 1.7855E-03 | -7.1945E-04 | 1.6251E-04 | -2.43E-05 | 2.5214E-06 | -1.8325E-07 | 9.1811E-09 | -3.0277E-10 | 5.9248E-12 | -5.2185E-14 |
| 12 | -1.012 | -1.8132E-01 | 9.9294E-02 | -4.5193E-02 | 1.5977E-02 | -4.2579E-03 | 8.455E-04 | -1.2471E-04 | 1.3625E-05 | -1.0945E-06 | 6.3633E-08 | -2.5993E-09 | 7.0638E-11 | -1.1453E-12 | 8.3766E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.544 for 1.54 / 56.1, 1.615 for 1.62 / 25.9 the focal length is 5.51 mm and the rays meet; with
  the printed ones it is 5.64 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Misprint in the table of the aspheres: A24 of surface 6 is printed as -2.1990E+01, here it is
  -2.199E+00. The terms before and after it are 6.25 and 0.51, and only with it do the rays of the
  whole field meet.
