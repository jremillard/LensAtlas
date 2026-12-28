# Miniature camera lens, 7 elements, 5.2 mm, f/2.2

- lens: US8947788B2/embodiment-6
- source: US8947788B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.2 mm at f/2.2, with a half field
of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 2.67174 | 0.26 | 1.64 / 23.3 | element 1, asphere |
| 3 | 2.13428 | 0.112 | air | asphere |
| 4 | 2.27362 | 0.99 | 1.535 / 56.3 | element 2, asphere |
| 5 | -12.6727 | 0.31 | air | asphere |
| 6 | -8.1064 | 0.469 | 1.64 / 23.3 | element 3, asphere |
| 7 | 9.3384 | 0.312 | air | asphere |
| 8 | 7.3332 | 0.591 | 1.544 / 55.9 | element 4, asphere |
| 9 | -8.577 | 0.339 | air | asphere |
| 10 | -1.81181 | 0.336 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.1229 | 0.05 | air | asphere |
| 12 | -96.5726 | 0.537 | 1.535 / 56.3 | element 6, asphere |
| 13 | -2.05204 | 0.321 | air | asphere |
| 14 | -13.9656 | 0.816 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.63324 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.72391 | 5.89055E-03 | 8.37979E-03 | -4.73178E-03 | 7.13033E-05 | 2.80938E-04 | 0 |
| 3 | -7.93836 | 3.41975E-03 | 8.93246E-03 | -6.05534E-03 | 2.04663E-03 | -3.6543E-04 | 0 |
| 4 | -4.82263 | -2.10063E-02 | 3.05839E-02 | -2.9662E-02 | 1.11528E-02 | 4.04056E-04 | -1.51237E-03 |
| 5 | -1 | -4.26244E-02 | -3.44627E-03 | 5.44796E-03 | -9.89224E-03 | 5.85395E-03 | -1.38569E-03 |
| 6 | -17.8425 | -8.41652E-02 | 4.44625E-02 | -3.06127E-02 | 1.65974E-02 | -5.09214E-03 | 7.32908E-04 |
| 7 | -0.864883 | -6.25474E-02 | 3.26241E-02 | -1.38002E-02 | 3.84785E-03 | -9.94127E-04 | 1.58774E-04 |
| 8 | -1 | -3.05721E-02 | -9.61223E-03 | 3.55155E-03 | -1.18542E-03 | -3.18188E-04 | 1.48513E-04 |
| 9 | -20 | 5.51924E-03 | -2.07962E-02 | 3.36547E-03 | 1.61109E-04 | 1.67176E-05 | -2.23509E-05 |
| 10 | -1.88282 | 1.08246E-01 | -8.37136E-02 | 4.27394E-02 | -1.53714E-02 | 3.5176E-03 | -3.78145E-04 |
| 11 | -2.41793 | 3.59674E-02 | -2.74465E-02 | 1.25947E-02 | -3.96363E-03 | 8.00038E-04 | -6.72732E-05 |
| 12 | -1 | -3.59634E-02 | 1.37844E-02 | -2.99095E-03 | 3.49422E-04 | -3.23093E-06 | -3.04845E-06 |
| 13 | -7.1559 | -6.25905E-03 | 1.47369E-04 | 3.98427E-03 | -1.30964E-03 | 1.63932E-04 | -7.54823E-06 |
| 14 | -0.136813 | -3.02949E-02 | 2.65203E-03 | 2.28052E-05 | 2.98654E-05 | 4.58361E-07 | -4.77717E-07 |
| 15 | -6.59361 | -1.97049E-02 | 2.82468E-03 | -3.50784E-04 | 2.6461E-05 | -1.30249E-06 | 3.02317E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.44 | mm | 0.164 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.71 | mm | 0.0537 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -33.4 | mm | 0.267 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
