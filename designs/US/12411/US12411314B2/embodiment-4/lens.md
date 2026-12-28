# Telephoto lens, 4 elements, 11.94 mm, f/3.49

- lens: US12411314B2/embodiment-4
- source: US12411314B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.94
- f_number: 3.49
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 11.94 mm at f/3.49, with a half field of 10.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.585 | air |  |
| 2 | 2.777 | 1.7 | 1.545 / 56.1 | element 1, asphere |
| 3 | 100 | 0.152 | air | asphere |
| 4 | -20.421 | 0.85 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.212 | 0.276 | air | asphere |
| 6 | infinity | 0.95 | air | stop |
| 7 | 6.739 | 1 | 1.66 / 20.4 | element 3, asphere |
| 8 | 18.45 | 0.124 | air | asphere |
| 9 | infinity | 0.04 | air |  |
| 10 | 22.417 | 1.1 | 1.544 / 56 | element 4, asphere |
| 11 | 6.45 | 4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.743 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.010155 | -4.2149E-04 | 8.2866E-04 | -5.0741E-04 | 2.0773E-04 | -4.0512E-05 | 3.3008E-06 | 0 |
| 3 | 0 | -4.3861E-03 | 2.852E-02 | -3.2182E-02 | 1.9758E-02 | -5.958E-03 | 6.1526E-04 | 2.8596E-05 |
| 4 | 0 | -3.2648E-03 | 3.1388E-02 | -4.1086E-02 | 2.8984E-02 | -1.0796E-02 | 1.8417E-03 | -8.7147E-05 |
| 5 | 3.6119 | 3.3447E-03 | 7.2585E-03 | -1.0987E-02 | 4.0046E-03 | 5.0493E-03 | -5.2013E-03 | 1.3824E-03 |
| 7 | 0 | 1.5841E-02 | 6.4878E-03 | -2.024E-02 | 2.8532E-02 | -2.1695E-02 | 8.5801E-03 | -1.3952E-03 |
| 8 | 0 | 1.4738E-02 | 4.1595E-02 | -1.2282E-01 | 1.8798E-01 | -1.5332E-01 | 6.3946E-02 | -1.0775E-02 |
| 10 | 0 | -3.1808E-02 | 5.33E-02 | -1.5419E-01 | 2.3312E-01 | -1.884E-01 | 7.765E-02 | -1.2861E-02 |
| 11 | 0 | -3.0431E-02 | 1.6877E-02 | -3.3516E-02 | 4.172E-02 | -2.871E-02 | 1.0162E-02 | -1.4456E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.94 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.21 | mm | 0.0417 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.56 | mm | 0.124 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.06 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
