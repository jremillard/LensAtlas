# Miniature camera lens, 8 elements, 5.229 mm, f/2

- lens: US11880019B2/embodiment-1
- source: US11880019B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.229
- f_number: 2
- half_field_deg: 25.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 5.229 mm at f/2, with a half field of
25.25 degrees.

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
- Half field: 25.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.503 | air | stop in the patent, stop |
| 2 | 1.743 | 0.638 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 11.418 | 0.05 | air | 2 in the patent, asphere |
| 4 | 5.288 | 0.2 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 9.39 | 0.052 | air | 4 in the patent, asphere |
| 6 | 20.433 | 0.234 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.684 | 0.166 | air | 6 in the patent, asphere |
| 8 | -18563.854 | 0.284 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 18.656 | 0.245 | air | 8 in the patent, asphere |
| 10 | 4.951 | 0.362 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 6.092 | 0.337 | air | 10 in the patent, asphere |
| 12 | -11.021 | 0.266 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -9.028 | 0.321 | air | 12 in the patent, asphere |
| 14 | -14.06 | 0.26 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | -5.18 | 0.775 | air | 14 in the patent, asphere |
| 16 | -3.255 | 0.442 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 8.392 | 0.275 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.383 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.98966 | 1.7462E-02 | -9.5211E-03 | 6.5829E-02 | -1.7257E-01 | 2.687E-01 | -2.5901E-01 | 1.4976E-01 |
| 3 | 24.928 | 7.9194E-03 | -1.4567E-03 | -1.9017E-03 | -9.3442E-04 | -5.257E-04 | -1.9437E-04 | 2.6754E-04 |
| 4 | 0.51019 | 2.5174E-03 | -4.9857E-03 | -5.1148E-03 | -1.9918E-03 | 4.5003E-04 | 1.0677E-03 | 4.7039E-04 |
| 5 | -149.2 | -5.0887E-02 | 1.907E-01 | -4.0959E-01 | 6.3048E-01 | -7.2469E-01 | 6.2353E-01 | -3.5679E-01 |
| 6 | -794.67 | -5.7401E-02 | 2.9265E-01 | -6.0919E-01 | 9.3828E-01 | -1.0607E+00 | 9.0366E-01 | -5.2807E-01 |
| 7 | 2.9327 | -3.8025E-02 | 2.1026E-01 | -4.6982E-01 | 1.0119E+00 | -1.7142E+00 | 2.2801E+00 | -1.956E+00 |
| 8 | 1000 | 1.5657E-02 | 1.6982E-01 | -3.6566E-01 | 9.1374E-01 | -1.442E+00 | 1.6008E+00 | -1.1501E+00 |
| 9 | 192.32 | -5.359E-03 | 1.2145E-01 | -2.0241E-02 | -3.0425E-01 | 1.3771E+00 | -2.9733E+00 | 3.5598E+00 |
| 10 | -30.339 | -1.1897E-01 | 9.0695E-02 | -3.6841E-01 | 1.3524E+00 | -3.222E+00 | 4.9176E+00 | -4.5924E+00 |
| 11 | -41.179 | -1.2836E-01 | 4.5648E-02 | -3.2693E-01 | 1.1064E+00 | -2.2353E+00 | 2.7733E+00 | -2.0689E+00 |
| 12 | -19.793 | -8.7291E-02 | -2.23E-01 | 8.1785E-01 | -2.3362E+00 | 4.2603E+00 | -4.887E+00 | 3.3841E+00 |
| 13 | 7.5045 | -7.1885E-02 | -1.0353E-01 | 2.7921E-01 | -4.6351E-01 | 5.4658E-01 | -4.344E-01 | 2.1258E-01 |
| 14 | -990.62 | -1.0933E-01 | -5.8309E-02 | 3.1207E-02 | 8.7659E-02 | -1.9198E-01 | 1.928E-01 | -1.1054E-01 |
| 15 | 5.2484 | -1.0145E-02 | -1.2089E-01 | 1.4594E-01 | -1.2082E-01 | 7.5573E-02 | -3.2128E-02 | 8.0691E-03 |
| 16 | -1.9974 | -7.6926E-02 | 2.6402E-02 | -3.1751E-03 | 4.4823E-04 | -1.0986E-04 | 3.0332E-05 | -3.9448E-06 |
| 17 | -166.59 | -6.2214E-02 | 1.764E-02 | -4.067E-03 | 7.4975E-04 | -1.415E-04 | 2.5915E-05 | -2.9883E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.7543E-02 | 6.313E-03 |
| 3 | 4.811E-06 | 9.9602E-06 |
| 4 | 1.1895E-05 | 1.3373E-05 |
| 5 | 1.1558E-01 | -1.5724E-02 |
| 6 | 1.7869E-01 | -2.5992E-02 |
| 7 | 9.0421E-01 | -1.7182E-01 |
| 8 | 4.5021E-01 | -6.9539E-02 |
| 9 | -2.233E+00 | 5.7394E-01 |
| 10 | 2.3751E+00 | -5.2333E-01 |
| 11 | 8.4784E-01 | -1.4731E-01 |
| 12 | -1.2891E+00 | 2.0782E-01 |
| 13 | -5.5812E-02 | 5.8728E-03 |
| 14 | 3.3356E-02 | -3.9723E-03 |
| 15 | -1.0177E-03 | 5.4979E-05 |
| 16 | 6.613E-08 | 1.9135E-09 |
| 17 | 1.9534E-07 | -5.2405E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.229 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.25 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
