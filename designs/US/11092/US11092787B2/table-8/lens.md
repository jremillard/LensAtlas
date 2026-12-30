# Miniature camera lens, 7 elements, 0.97 mm, f/2.08

- lens: US11092787B2/table-8
- source: US11092787B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 2.08
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal length
is 0.97 mm at f/2.08, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.406 | 1.2 | 1.51680 / 64.2 | element 1 |
| 2 | 3.155 | 1.87 | air |  |
| 3 | 500.000 | 0.55 | 1.68946 / 52.7 | element 2, asphere |
| 4 | 1.555 | 1.41 | air | asphere |
| 5 | 5.921 | 1.48 | 1.82943 / 37.0 | element 3, asphere |
| 6 | -3.314 | 0.3 | air | asphere |
| 7 | infinity | 0.04 | air | stop |
| 8 | 4.002 | 0.77 | 1.54410 / 56.1 | element 4, asphere |
| 9 | -1.401 | 0.1 | air | asphere |
| 10 | -1.407 | 0.4 | 1.65100 / 21.5 | element 5, asphere |
| 11 | 10.150 | 0.05 | air | asphere |
| 12 | 2.134 | 0.8 | 1.54410 / 56.1 | element 6, asphere |
| 13 | -4.850 | 0.07 | air | asphere |
| 14 | 1.783 | 0.45 | 1.65100 / 21.5 | element 7, asphere |
| 15 | 1.402 | 0.45 | air | asphere |
| 16 | infinity | 0.11 | 1.51680 / 64.2 | filter or cover glass |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -50 | 2.354156E-02 | -8.688458E-03 | 1.518682E-03 | -1.477516E-04 | 7.627254E-06 | -1.61879E-07 |
| 4 | -0.718664 | -9.291956E-04 | 3.264288E-02 | -3.180591E-02 | 1.218681E-02 | -2.135592E-03 | 1.416321E-04 |
| 5 | -7.090288 | -2.765559E-02 | 4.254772E-03 | 0 | 0 | 0 | 0 |
| 6 | -1.797228 | 3.079442E-03 | -1.015506E-03 | 0 | 0 | 0 | 0 |
| 8 | -6.622161 | -4.565041E-02 | -3.072288E-01 | 8.578687E-01 | -2.375742E+00 | 0 | 0 |
| 9 | 1.643386 | -5.247123E-01 | 1.894773E+00 | -3.426369E+00 | 2.22608E+00 | 0 | 0 |
| 10 | -0.933139 | -5.503547E-01 | 2.741931E+00 | -5.372909E+00 | 3.528928E+00 | 0 | 0 |
| 11 | 98.782576 | -1.742088E-01 | 8.380084E-01 | -1.176658E+00 | 7.10796E-01 | -1.762279E-01 | 0 |
| 12 | -5.064939 | -1.02842E-02 | -4.388381E-02 | 9.351576E-02 | -5.649321E-02 | 9.817178E-03 | 0 |
| 13 | -49.920795 | -8.899414E-02 | 4.717652E-02 | -1.651805E-01 | 1.656927E-01 | -3.937151E-02 | 0 |
| 14 | -22.254027 | -6.05587E-02 | -4.885888E-01 | 5.420577E-01 | -3.048819E-01 | 1.185161E-01 | -2.28753E-02 |
| 15 | -1.464766 | -2.738894E-01 | 5.407609E-02 | 4.48928E-02 | -3.859735E-02 | 1.271113E-02 | -1.697834E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.97 | mm | 0.00681 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
