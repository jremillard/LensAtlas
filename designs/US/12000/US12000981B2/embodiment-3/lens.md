# Miniature camera lens, 8 elements, 9 mm, f/1.91

- lens: US12000981B2/embodiment-3
- source: US12000981B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 1.91
- half_field_deg: 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 9 mm at f/1.91, with a half
field of 23.65 degrees.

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
- Half field: 23.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.032 | air | stop in the patent, stop |
| 2 | 3.048 | 1.55 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.388 | 0.05 | air | 2 in the patent, asphere |
| 4 | 2.822 | 0.346 | 1.68 / 18.4 | 3 in the patent, element 2, asphere |
| 5 | 3.143 | 0.349 | air | 4 in the patent, asphere |
| 6 | 108.042 | 0.684 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -6.896 | 0.05 | air | 6 in the patent, asphere |
| 8 | 38.699 | 0.32 | 1.68 / 18.4 | 7 in the patent, element 4, asphere |
| 9 | 4.66 | 0.771 | air | 8 in the patent, asphere |
| 10 | -14.909 | 0.38 | 1.68 / 18.4 | 9 in the patent, element 5, asphere |
| 11 | -26.424 | 0.523 | air | 10 in the patent, asphere |
| 12 | -5.06 | 0.634 | 1.68 / 18.4 | 11 in the patent, element 6, asphere |
| 13 | -3.691 | 0.05 | air | 12 in the patent, asphere |
| 14 | 61.223 | 0.5 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 7.817 | 1.218 | air | 14 in the patent, asphere |
| 16 | 951.291 | 0.577 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 8.651 | 0.4 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.519 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22602 | 9.7046E-04 | -1.2407E-03 | 8.5568E-04 | -2.8584E-04 | 4.4379E-05 | -2.6436E-06 | 0 |
| 3 | 4.6226 | -1.8957E-01 | 2.363E-01 | -1.6658E-01 | 7.5623E-02 | -2.3095E-02 | 4.7403E-03 | -6.2568E-04 |
| 4 | -8.7718 | -2.1173E-01 | 2.6461E-01 | -1.794E-01 | 8.0347E-02 | -2.5039E-02 | 5.4154E-03 | -7.6615E-04 |
| 5 | -9.7055 | -1.0164E-01 | 1.1878E-01 | -8.4405E-02 | 5.1498E-02 | -2.4809E-02 | 8.0992E-03 | -1.6112E-03 |
| 6 | 10 | -2.082E-03 | 5.323E-03 | 1.0692E-02 | -8.2831E-03 | 2.2791E-03 | -2.3298E-04 | -1.459E-07 |
| 7 | -16.794 | 1.4761E-01 | -2.4404E-01 | 2.3471E-01 | -1.3295E-01 | 4.5314E-02 | -9.3612E-03 | 1.1431E-03 |
| 8 | 7.882 | 1.0864E-01 | -2.8947E-01 | 3.1908E-01 | -2.0101E-01 | 7.8157E-02 | -1.9147E-02 | 2.8902E-03 |
| 9 | -6.8699 | -1.0133E-02 | -5.0898E-02 | 6.9023E-02 | -4.029E-02 | 1.2642E-02 | -2.1438E-03 | 1.6203E-04 |
| 10 | 19.213 | -5.6241E-03 | -3.4681E-02 | 2.2231E-02 | -4.3664E-03 | -7.8005E-04 | 2.3299E-04 | 0 |
| 11 | 3.5347 | 6.3197E-03 | -4.0093E-02 | 2.6301E-02 | -1.0399E-02 | 4.0947E-03 | -1.5466E-03 | 3.4071E-04 |
| 12 | -3.5142 | 3.8791E-02 | -3.9622E-02 | 1.1019E-02 | 3.9623E-03 | -6.6516E-03 | 3.7299E-03 | -1.0961E-03 |
| 13 | -5.2432 | -9.1301E-03 | 3.1365E-03 | -4.4722E-03 | 1.9478E-03 | -1.0028E-03 | 4.3014E-04 | -9.2953E-05 |
| 14 | 10 | -1.0256E-01 | 4.3285E-02 | -1.3688E-02 | 9.5503E-04 | 7.1454E-04 | -1.8762E-04 | 1.1133E-05 |
| 15 | -3.9755 | -7.2259E-02 | 2.8214E-02 | -1.0879E-02 | 3.1696E-03 | -6.1377E-04 | 7.4406E-05 | -5.1368E-06 |
| 16 | 10.008 | -1.8911E-02 | 7.3782E-03 | -3.7543E-03 | 1.1157E-03 | -1.9391E-04 | 2.0749E-05 | -1.3592E-06 |
| 17 | -23.168 | -2.1296E-02 | 7.2738E-03 | -2.7559E-03 | 6.4636E-04 | -9.4249E-05 | 8.692E-06 | -4.9417E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 4.7688E-05 | -1.5849E-06 |
| 4 | 6.2707E-05 | -2.2262E-06 |
| 5 | 1.7551E-04 | -8.0714E-06 |
| 6 | 7.7304E-07 | 1.129E-08 |
| 7 | -7.5706E-05 | 2.0921E-06 |
| 8 | -2.4546E-04 | 8.9459E-06 |
| 9 | -1.563E-06 | 0 |
| 10 | 0 | 0 |
| 11 | -2.8859E-05 | 0 |
| 12 | 1.6261E-04 | -9.4768E-06 |
| 13 | 7.3826E-06 | 0 |
| 14 | 4.4348E-07 | 0 |
| 15 | 1.5337E-07 | 0 |
| 16 | 5.0148E-08 | -7.9735E-10 |
| 17 | 1.5735E-08 | -2.1298E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.65 deg | 4 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
