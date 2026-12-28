# Miniature camera lens, 5 elements, 3 mm, f/2.28

- lens: US8369027B2/embodiment-1
- source: US8369027B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.28
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.28, with a half
field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.37086 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 2 | -42.316 | 0.002 | air | asphere |
| 3 | infinity | 0.028 | air | stop |
| 4 | 55.5115 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.0897 | 0.416 | air | asphere |
| 6 | -2.04498 | 0.257 | 1.64 / 23.3 | element 3, asphere |
| 7 | -10.5483 | 0.048 | air | asphere |
| 8 | -5.2775 | 0.719 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.6008 | 0.153 | air | asphere |
| 10 | -2.65305 | 0.372 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.97214 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.8433 | 2.83655E-01 | -4.64186E-01 | 2.14773E-01 | -8.78783E-02 | -8.94184E-01 | 1.03756E+00 | -5.98275E-03 |
| 2 | -99 | -4.82434E-01 | 1.37888E+00 | -2.51317E+00 | 2.51184E+00 | -1.96875E+00 | 1.49388E+00 | 3.60791E-08 |
| 4 | 99 | -3.63746E-01 | 2.02144E+00 | -3.80292E+00 | 3.96236E+00 | 1.41467E+00 | -4.51671E+00 | 3.08911E-08 |
| 5 | 45.2277 | 2.47545E-03 | 8.80386E-02 | 1.0616E+00 | -2.97885E+00 | 3.43937E+00 | -1.14527E+00 | 3.18903E-08 |
| 6 | 6.27428 | -2.43249E-01 | -6.34867E-01 | 4.43834E-01 | 2.81205E+00 | -1.91108E+00 | -6.67705E-03 | 0 |
| 7 | -50 | -4.20534E-01 | 3.75802E-01 | -5.53883E-01 | 1.06677E+00 | -5.57289E-01 | -1.0992E-02 | 0 |
| 8 | -15.5945 | -4.70621E-01 | 1.04475E+00 | -1.21106E+00 | 1.09751E+00 | -6.77397E-01 | 2.26782E-01 | -4.43605E-02 |
| 9 | -2.89589 | -3.91458E-01 | 4.6881E-01 | -4.02764E-01 | 4.27445E-01 | -2.17134E-01 | 3.00043E-02 | 7.54561E-04 |
| 10 | 0 | 3.72311E-03 | -4.28023E-04 | 3.28592E-02 | -4.5165E-02 | 2.98118E-02 | -9.74469E-03 | 1.29684E-03 |
| 11 | -9.94146 | -1.60432E-01 | 1.19515E-01 | -7.08371E-02 | 2.58514E-02 | -5.3395E-03 | 4.69273E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.71 | mm | 0.0857 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.28 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
