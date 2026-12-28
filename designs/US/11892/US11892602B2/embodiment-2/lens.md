# Miniature camera lens, 8 elements, 6.484 mm, f/2.8

- lens: US11892602B2/embodiment-2
- source: US11892602B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.484
- f_number: 2.8
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.484 mm at f/2.8, with a
half field of 27.9 degrees.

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
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.45 | air | stop in the patent, stop |
| 2 | 1.669 | 0.854 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 12.532 | 0.03 | air | 2 in the patent, asphere |
| 4 | 6.461 | 0.242 | 1.6359 / 23.82 | 3 in the patent, element 2, asphere |
| 5 | 4.012 | 0.134 | air | 4 in the patent, asphere |
| 6 | 13.933 | 0.246 | 1.6501 / 21.44 | 5 in the patent, element 3, asphere |
| 7 | 11.658 | 0.131 | air | 6 in the patent, asphere |
| 8 | -7.815 | 0.375 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | -6.116 | 0.147 | air | 8 in the patent, asphere |
| 10 | -6.867 | 0.637 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 11.501 | 0.465 | air | 10 in the patent, asphere |
| 12 | 6.814 | 0.267 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 3.871 | 0.343 | air | 12 in the patent, asphere |
| 14 | -16.429 | 1 | 1.6153 / 25.94 | 13 in the patent, element 7, asphere |
| 15 | -5.747 | 0.03 | air | 14 in the patent, asphere |
| 16 | 5.949 | 0.706 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 3.147 | 0.2 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.737 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0525 | 4.5055E-03 | 5.2528E-04 | 3.1426E-03 | -4.9593E-03 | 4.675E-03 | -3.7823E-03 | 1.9529E-03 |
| 3 | 66.903 | -2.9698E-02 | 2.0575E-01 | -5.4155E-01 | 8.0358E-01 | -7.0329E-01 | 3.3208E-01 | -4.6422E-02 |
| 4 | 27.304 | -6.502E-02 | 2.3782E-01 | -5.8584E-01 | 8.6711E-01 | -7.5225E-01 | 3.7891E-01 | -1.032E-01 |
| 5 | -68.95 | 1.0157E-01 | -1.7742E-01 | 4.321E-01 | -9.6035E-01 | 1.6672E+00 | -1.8769E+00 | 1.2674E+00 |
| 6 | 39.613 | -2.4225E-02 | 7.2893E-03 | -4.2577E-03 | 2.4368E-02 | -4.6825E-02 | 4.3197E-02 | -1.078E-02 |
| 7 | -98.162 | -2.5107E-02 | -2.4021E-02 | 8.1352E-02 | -7.8416E-02 | -4.5337E-02 | 1.3048E-01 | -4.5624E-02 |
| 8 | -18.599 | -9.7184E-03 | -3.4776E-02 | 4.1579E-02 | -2.7522E-02 | -1.3065E-01 | 2.0951E-01 | -8.8996E-02 |
| 9 | 5.2854 | -1.1527E-02 | -2.8278E-02 | 1.71E-02 | -9.9059E-02 | 1.5021E-01 | -1.2919E-01 | 4.9514E-02 |
| 10 | 38.659 | -9.1693E-02 | -1.0768E-02 | 6.2741E-03 | -1.0307E-01 | 2.1976E-01 | -2.2563E-01 | 9.6067E-02 |
| 11 | -35.049 | -4.6699E-02 | 4.1589E-02 | -3.8432E-02 | 3.7813E-02 | -1.9916E-02 | 4.8122E-03 | -3.4824E-04 |
| 12 | 15.126 | -1.7934E-01 | 1.0264E-01 | -3.5482E-02 | 1.4902E-02 | -2.6475E-02 | 3.2318E-02 | -1.9761E-02 |
| 13 | -6.61 | -1.5038E-01 | 6.0742E-02 | -1.5666E-03 | -8.5795E-03 | 1.4542E-03 | 2.8452E-03 | -1.9581E-03 |
| 14 | 44.159 | 4.0001E-02 | -6.4104E-02 | 4.2307E-02 | -1.2179E-02 | -5.9614E-04 | 1.6467E-03 | -5.5231E-04 |
| 15 | -46.421 | -2.7949E-02 | 7.6773E-03 | -9.5143E-03 | 5.8657E-03 | -1.9672E-03 | 4.3399E-04 | -6.5175E-05 |
| 16 | -11.571 | -1.0906E-01 | 3.0056E-02 | -6.7765E-03 | -1.3967E-03 | 1.653E-03 | -4.8322E-04 | 6.8033E-05 |
| 17 | -3.6497 | -8.7905E-02 | 3.6259E-02 | -1.3314E-02 | 3.7195E-03 | -7.721E-04 | 1.1482E-04 | -1.1483E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.5851E-04 | -2.3472E-05 |
| 3 | -2.7208E-02 | 1.0167E-02 |
| 4 | 1.1951E-02 | -5.7584E-05 |
| 5 | -4.6603E-01 | 7.2027E-02 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 5.9495E-03 | -7.1993E-04 |
| 13 | 5.0018E-04 | -4.7351E-05 |
| 14 | 8.4387E-05 | -5.1978E-06 |
| 15 | 5.9202E-06 | -2.3816E-07 |
| 16 | -4.7998E-06 | 1.3651E-07 |
| 17 | 6.8242E-07 | -1.7946E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.484 | mm | 0.0259 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.9 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
