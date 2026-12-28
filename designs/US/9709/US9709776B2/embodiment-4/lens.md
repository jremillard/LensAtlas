# Miniature camera lens, 6 elements, 5.58 mm, f/2.75

- lens: US9709776B2/embodiment-4
- source: US9709776B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 2.75
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.58 mm at f/2.75, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop |
| 2 | 1.546 | 0.815 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.091 | 0.155 | air | asphere |
| 4 | 9.543 | 0.205 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.611 | 0.371 | air | asphere |
| 6 | -11.347 | 0.205 | 1.639 / 23.5 | element 3, asphere |
| 7 | -29.285 | 0.152 | air | asphere |
| 8 | 15.165 | 1.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | -11.051 | 0.849 | air | asphere |
| 10 | 10.518 | 0.414 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.048 | 0.117 | air | asphere |
| 12 | -186.178 | 0.842 | 1.639 / 23.5 | element 6, asphere |
| 13 | -45.93 | 0.23 | air | asphere |
| 14 | infinity | 0.185 | 1.517 / 64.2 |  |
| 15 | infinity | 0.083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.047011 | 1.0072E-02 | -4.0708E-03 | 3.4011E-02 | -3.0225E-02 | 1.7505E-02 | 0 | 0 |
| 3 | 89.405 | -1.9114E-02 | 7.724E-03 | 4.7162E-01 | -1.0013E+00 | 9.0859E-01 | -3.3097E-01 | 0 |
| 4 | 81.022 | -1.4665E-01 | 3.6014E-01 | 2.8994E-01 | -1.6634E+00 | 1.8227E+00 | -7.5139E-01 | 0 |
| 5 | -3.8316 | -7.0331E-02 | 4.9295E-01 | -1.7166E-01 | -3.9175E-01 | 2.2188E-01 | 0 | 0 |
| 6 | 69.809 | -2.586E-02 | 1.2732E-01 | 3.0614E-01 | -6.8486E-01 | 5.7185E-01 | -2.0705E-01 | 0 |
| 7 | -90 | 1.6955E-03 | 9.301E-02 | 1.597E-01 | -3.6935E-01 | 3.1343E-01 | -1.066E-01 | 0 |
| 8 | 54.223 | 6.9458E-04 | 2.1789E-02 | -2.3084E-04 | 0 | 0 | 0 | 0 |
| 9 | 63.041 | -1.7483E-02 | 7.8075E-03 | 6.4803E-04 | 0 | 0 | 0 | 0 |
| 10 | 44.27 | -2.1155E-01 | -7.8642E-02 | 1.8052E-01 | -1.0363E-01 | 1.4168E-02 | 8.5045E-03 | -2.6762E-03 |
| 11 | -0.3896 | -2.4264E-01 | 6.3585E-02 | 7.3255E-02 | -8.1094E-02 | 3.3897E-02 | -6.6183E-03 | 4.9559E-04 |
| 12 | -90 | -7.7637E-02 | 1.5508E-01 | -1.128E-01 | 4.2033E-02 | -8.8192E-03 | 1.086E-03 | -7.3663E-05 |
| 13 | -90 | -9.7173E-02 | 1.2805E-01 | -7.5323E-02 | 2.4102E-02 | -4.4341E-03 | 4.4537E-04 | -1.9787E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.12 | mm | 0.233 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.96 | mm | 0.0957 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 95.19 | mm | 0.762 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
