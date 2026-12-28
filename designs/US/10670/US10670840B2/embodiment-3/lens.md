# Miniature camera lens, 5 elements, 8.75 mm, f/2.62

- lens: US10670840B2/embodiment-3
- source: US10670840B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.75
- f_number: 2.62
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.75 mm at f/2.62, with a half field of 18.8 degrees.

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
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.921 / 24 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 2.668 | 0.561 | 1.544 / 55.9 | element 1, asphere |
| 4 | 4.495 | 0.269 | air | asphere |
| 5 | infinity | 0.232 | air | stop |
| 6 | -6.13 | 0.293 | 1.642 / 22.5 | element 2, asphere |
| 7 | 3.738 | 0.301 | air | asphere |
| 8 | infinity | 0.107 | air |  |
| 9 | 3.493 | 0.659 | 1.671 / 19.3 | element 3, asphere |
| 10 | 100 | 0.107 | air | asphere |
| 11 | 6.757 | 0.875 | 1.544 / 56 | element 4, asphere |
| 12 | -2.727 | 0.04 | air | asphere |
| 13 | 3.13 | 0.462 | 1.584 / 28.2 | element 5, asphere |
| 14 | 1.348 | 2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 4.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.53989 | 1.1326E-04 | 3.452E-03 | -3.3133E-03 | 7.8641E-04 | -1.8107E-04 | 0 | 0 |
| 4 | -13.773 | 1.5819E-02 | -1.64E-03 | 1.0227E-03 | -1.6664E-03 | 2.1179E-04 | 0 | 0 |
| 6 | -77.381 | -1.1483E-01 | 1.3944E-01 | -8.2408E-02 | 2.6725E-02 | -4.5558E-03 | 3.0717E-04 | 0 |
| 7 | -5.7497 | -1.2405E-01 | 1.2782E-01 | -5.4463E-02 | 5.858E-03 | 3.0857E-03 | -1.0421E-03 | 9.179E-05 |
| 9 | -3.0749 | -4.7438E-02 | -2.3459E-03 | 2.4705E-02 | -1.5522E-02 | 4.2991E-03 | -5.3725E-04 | 2.4506E-05 |
| 10 | -99 | 3.3127E-02 | -1.1864E-01 | 1.2602E-01 | -6.8475E-02 | 2.0565E-02 | -3.2972E-03 | 2.2695E-04 |
| 11 | -11.477 | 7.7569E-02 | -1.4989E-01 | 1.3996E-01 | -6.7694E-02 | 1.7316E-02 | -2.3017E-03 | 1.278E-04 |
| 12 | -26.643 | 7.6913E-03 | -7.8236E-02 | 1.034E-01 | -6.3023E-02 | 1.9834E-02 | -3.1974E-03 | 2.101E-04 |
| 13 | -14.214 | 4.6259E-02 | -1.7295E-01 | 2.2448E-01 | -1.5595E-01 | 5.9342E-02 | -1.1658E-02 | 9.2863E-04 |
| 14 | -6.2326 | 8.3176E-02 | -1.3962E-01 | 1.5028E-01 | -1.0349E-01 | 4.2319E-02 | -9.2595E-03 | 8.3402E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.75 | mm | 0.035 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.89 | mm | 0.0871 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.58 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
