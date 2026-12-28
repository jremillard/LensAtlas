# Camera lens, 5 elements, 13.47 mm, f/1.6

- lens: US10095006B2/embodiment-6
- source: US10095006B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.47
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 13.47 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 19.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.113 | air | stop |
| 2 | 4.922290279 | 3.339 | 1.565 / 58 | element 1, asphere |
| 3 | -53.74224765 | 0.084 | air | asphere |
| 4 | 9.092012059 | 0.544 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.21042992 | 0.966 | air | asphere |
| 6 | 3.683586509 | 0.451 | 1.514 / 56.8 | element 3, asphere |
| 7 | 3.501874076 | 3.337 | air | asphere |
| 8 | -45.38228587 | 1.548 | 1.661 / 20.4 | element 4, asphere |
| 9 | -7.397222308 | 1.008 | air | asphere |
| 10 | -12.11698556 | 0.653 | 1.607 / 26.6 | element 5, asphere |
| 11 | 11.89928321 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 1.772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2667223 | 5.501814E-05 | 6.020574E-07 | 5.261289E-07 | -3.124943E-08 |
| 3 | -49.19163 | 1.597687E-04 | 1.306779E-05 | -1.030069E-06 | 2.978434E-08 |
| 4 | 0.9119808 | -2.542099E-03 | 6.291991E-05 | 5.358407E-06 | -1.904403E-07 |
| 5 | 0.2759591 | -3.169664E-03 | 9.450519E-05 | -4.647883E-06 | 1.499067E-06 |
| 6 | -0.5453671 | -7.332879E-03 | 5.37645E-05 | -7.735317E-06 | 2.630914E-06 |
| 7 | 0.01856485 | -1.014661E-02 | -9.620627E-05 | 2.261729E-06 | 4.760222E-07 |
| 8 | -30.72781 | -2.853164E-03 | -3.514561E-04 | -4.10366E-07 | -2.223779E-06 |
| 9 | -0.0179736 | 4.983882E-04 | -3.504405E-04 | 8.19119E-06 | -1.911541E-07 |
| 10 | 1.20962 | -3.81812E-03 | 2.374534E-04 | 3.655519E-06 | -3.9163E-07 |
| 11 | -50 | -4.368756E-03 | 1.66132E-04 | -1.267749E-06 | -9.890951E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4695 | mm | 0.0539 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.123 | mm | 0.065 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.309 | mm | 0.0985 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -879.95 | mm | 7.04 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.041 | mm | 0.104 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.724 | mm | 0.0778 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -12.4144), `f_element4` (calculated 13.1569): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's low-Abbe index is a
  d-line value.
