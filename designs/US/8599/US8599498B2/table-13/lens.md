# Miniature camera lens, 5 elements, 5.08 mm, f/3

- lens: US8599498B2/table-13
- source: US8599498B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 3
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 5.08 mm at f/3, with a half
field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.403957 | 1.032 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.975371 | 0.07 | air | asphere |
| 3 | 3.368716 | 0.415 | 1.614 / 25.6 | element 2, asphere |
| 4 | 1.28788 | 0.224 | air | asphere |
| 5 | infinity | 0.073 | air | stop |
| 6 | 32.925096 | 1.308 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.728227 | 0.467 | air | asphere |
| 8 | -302.236702 | 0.391 | 1.607 / 26.6 | element 4, asphere |
| 9 | 1000 | 0.512 | air | asphere |
| 10 | -1.780382 | 0.847 | 1.544 / 55.9 | element 5, asphere |
| 11 | -24.390244 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.348618 | 3.77036E-03 | -1.26794E-03 | 9.07561E-04 | -1.59916E-04 | -5.87421E-05 | 0 | 0 |
| 2 | -20 | 1.23963E-02 | 5.33511E-03 | -6.88388E-03 | 2.58305E-03 | -3.57936E-04 | 0 | 0 |
| 3 | -2.81273 | -1.03029E-01 | 5.79647E-02 | -8.30148E-03 | -5.69145E-04 | -2.31691E-04 | 0 | 0 |
| 4 | 0.231916 | -1.57378E-01 | 9.00249E-02 | -1.17293E-02 | 1.76621E-01 | 8.20698E-02 | 0 | 0 |
| 6 | 6.22669 | -1.10292E-02 | -2.17692E-01 | 8.82021E-01 | -1.80251E+00 | 1.53165E+00 | 0 | 0 |
| 7 | -2.11614 | -1.3293E-01 | -1.40989E-02 | 4.09316E-02 | -5.40967E-02 | 1.53839E-02 | 0 | 0 |
| 8 | 20 | -1.37076E-01 | -5.18178E-02 | 7.21959E-02 | -2.42024E-02 | -1.60105E-02 | 8.68884E-03 | 0 |
| 9 | 450992 | -6.19679E-02 | -5.20863E-02 | 7.6185E-02 | -4.20107E-02 | 1.18587E-02 | -1.66871E-03 | 0 |
| 10 | 0.316816 | -1.32263E-02 | -1.53579E-03 | 1.16394E-02 | 2.41981E-04 | -2.86766E-04 | -2.45942E-04 | 1.32261E-05 |
| 11 | -164.795 | -4.91316E-02 | 4.1031E-03 | -6.27601E-04 | 1.48395E-04 | -3.30844E-05 | -7.42664E-06 | 2.05482E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -382.13 | mm | 3.06 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.58 | mm | 0.0286 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
