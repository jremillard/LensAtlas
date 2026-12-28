# Miniature camera lens, 4 elements, 2.08 mm, f/2.65

- lens: US8358475B2/embodiment-7
- source: US8358475B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 2.65
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.08 mm at f/2.65, with a
half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67088 | 0.337 | 1.544 / 55.9 | element 1, asphere |
| 2 | -17.6636 | 0.116 | air | asphere |
| 3 | infinity | 0.393 | air | stop |
| 4 | -1.26165 | 0.28 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.32381 | 0.05 | air | asphere |
| 6 | 1.29778 | 0.296 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.3364 | 0.317 | air | asphere |
| 8 | 0.89306 | 0.32 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.87123 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.18567 | -1.23058E-01 | 1.01511E-01 | -8.87227E-01 | 4.75244E-01 | 9.03393E-01 | 4.67125E-01 |
| 2 | 3 | -1.3985E-01 | -1.98799E-01 | -3.10685E-01 | 4.1443E+00 | -5.32294E+00 | 2.71994E+00 |
| 4 | -1.49994 | 1.09641E-01 | 1.30853E+00 | -2.05293E+00 | -4.84885E+00 | 9.28536E+00 | -4.50963E+00 |
| 5 | -12.381 | -3.75391E-01 | 8.44032E-01 | 7.61423E-01 | -2.1296E+00 | 7.09776E-01 | -3.61442E-01 |
| 6 | -0.220674 | -2.56182E-01 | 1.78359E-02 | 8.02727E-02 | -1.07003E-01 | 4.12465E-02 | -1.06896E-02 |
| 7 | -0.95234 | -2.44175E-01 | 8.07598E-02 | -1.55546E-02 | -1.41286E-02 | 4.82046E-03 | -3.23944E-03 |
| 8 | -1.22145 | -4.94208E-01 | 2.47362E-01 | -1.86934E-01 | 5.38811E-02 | -3.04009E-03 | -2.50595E-04 |
| 9 | -1.01261 | -4.66458E-01 | 2.02558E-01 | -9.80447E-02 | 1.52246E-02 | -2.42882E-03 | 1.5457E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 57.11 | mm | 0.457 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.3 | mm | 0.178 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.72 | mm | 0.126 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
