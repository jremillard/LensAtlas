# Miniature camera lens, 5 elements, 2.98 mm, f/2.28

- lens: US8369027B2/embodiment-2
- source: US8369027B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.28
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.98 mm at f/2.28, with a
half field of 37.4 degrees.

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
| 1 | 1.48816 | 0.464 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.7371 | -0.003 | air | asphere |
| 3 | infinity | 0.043 | air | stop |
| 4 | 100 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.7733 | 0.347 | air | asphere |
| 6 | -7.3451 | 0.26 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.5844 | 0.119 | air | asphere |
| 8 | -4.7535 | 0.717 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.62471 | 0.228 | air | asphere |
| 10 | -3.5164 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.92915 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.462 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.8358 | 3.9618E-01 | -7.74711E-01 | 7.10962E-01 | -2.87028E-01 | -8.96631E-01 | 1.05298E+00 | -5.98276E-03 |
| 2 | 99 | -4.58729E-01 | 1.58097E+00 | -3.12469E+00 | 3.26869E+00 | -1.96875E+00 | 1.49388E+00 | 8.03932E-09 |
| 4 | -99 | -4.94364E-01 | 2.43974E+00 | -4.82449E+00 | 4.94838E+00 | 1.41467E+00 | -4.51671E+00 | 2.88069E-09 |
| 5 | -1.79663 | -2.1518E-01 | 6.93206E-01 | -3.8547E-01 | -1.12837E+00 | 3.43937E+00 | -1.14527E+00 | 3.22775E-09 |
| 6 | 32.476 | -6.69916E-01 | -4.94982E-03 | -1.73169E-01 | 2.88291E+00 | -1.90503E+00 | -6.6771E-03 | 0 |
| 7 | -38.9145 | -5.50585E-01 | 6.50135E-01 | -7.48054E-01 | 9.43783E-01 | -3.99774E-01 | -5.53017E-03 | 0 |
| 8 | -54.012 | -3.339E-01 | 8.89009E-01 | -1.22266E+00 | 1.16302E+00 | -6.8864E-01 | 1.95674E-01 | -1.76978E-02 |
| 9 | -2.81788 | -3.16718E-01 | 4.06687E-01 | -3.89371E-01 | 4.44792E-01 | -2.25636E-01 | 1.73708E-02 | 9.40196E-03 |
| 10 | 0 | -5.611E-02 | -1.78692E-03 | 3.29201E-02 | -4.31605E-02 | 3.0665E-02 | -9.8195E-03 | 1.15431E-03 |
| 11 | -8.82541 | -1.773E-01 | 1.23613E-01 | -7.24353E-02 | 2.61032E-02 | -5.29966E-03 | 4.57949E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.91 | mm | 0.0633 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.96 | mm | 0.0397 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
