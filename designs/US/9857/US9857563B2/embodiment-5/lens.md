# Miniature camera lens, 6 elements, 6.03 mm, f/2.65

- lens: US9857563B2/embodiment-5
- source: US9857563B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.03
- f_number: 2.65
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.03 mm at f/2.65, with a half field of 23.7 degrees.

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
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.536 | air | stop |
| 2 | 1.441 | 0.786 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.219 | 0.123 | air | asphere |
| 4 | -5.496 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 18.897 | 0.318 | air | asphere |
| 6 | -7.644 | 0.22 | 1.639 / 23.3 | element 3, asphere |
| 7 | 6.581 | 0.342 | air | asphere |
| 8 | -17.38 | 0.348 | 1.66 / 20.4 | element 4, asphere |
| 9 | -4.192 | 0.043 | air | asphere |
| 10 | -3.652 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | -15.019 | 0.27 | air | asphere |
| 12 | infinity | 0.993 | air |  |
| 13 | -3.648 | 0.666 | 1.544 / 55.9 | element 6, asphere |
| 14 | -100 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3797 | 1.5197E-02 | -5.2162E-03 | 1.7813E-02 | -1.5112E-02 | 4.9246E-03 | 0 | 0 |
| 3 | 47.788 | 1.5368E-01 | -2.9244E-01 | 2.8322E-01 | -1.3528E-01 | 2.5964E-02 | 0 | 0 |
| 4 | -89.66 | 3.5394E-01 | -8.5848E-01 | 1.236E+00 | -1.1167E+00 | 5.9986E-01 | -1.5592E-01 | 0 |
| 5 | 15.295 | 3.6785E-01 | -7.1934E-01 | 9.4009E-01 | -3.9508E-01 | -4.1336E-01 | 2.5969E-01 | 0 |
| 6 | 23.943 | 3.262E-02 | 1.9951E-01 | -7.235E-01 | 3.3441E+00 | -7.7716E+00 | 8.2903E+00 | -3.6753E+00 |
| 7 | -11.188 | -7.1469E-02 | 2.0823E-01 | 2.4484E-01 | -4.0878E-01 | 8.5258E-02 | 0 | 0 |
| 8 | -61.907 | -1.1057E-01 | -5.3436E-01 | 1.5763E+00 | -2.4444E+00 | 1.4109E+00 | 0 | 0 |
| 9 | -89.215 | -2.3091E-01 | -8.8783E-01 | 4.6774E+00 | -9.644E+00 | 9.738E+00 | -4.8655E+00 | 1.0317E+00 |
| 10 | 9.2826 | -2.8343E-01 | -4.2018E-01 | 5.1135E+00 | -1.2125E+01 | 1.3293E+01 | -7.0505E+00 | 1.4746E+00 |
| 11 | 81.689 | -2.2854E-01 | 6.8713E-01 | -8.242E-01 | 5.9492E-01 | -2.7674E-01 | 7.799E-02 | -1.0271E-02 |
| 13 | -40.579 | -2.4705E-01 | 2.1587E-01 | -1.0934E-01 | 3.6599E-02 | -7.8216E-03 | 9.6675E-04 | -5.219E-05 |
| 14 | -35.329 | -1.8495E-01 | 1.0248E-01 | -3.1473E-02 | 3.9228E-03 | 3.7195E-04 | -1.7925E-04 | 1.6845E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.43 | mm | 0.0514 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.28 | mm | 0.0662 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.98 | mm | 0.0558 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
