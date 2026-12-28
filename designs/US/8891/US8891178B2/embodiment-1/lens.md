# Infrared lens, 4 elements, 6.94 mm, f/2.8

- lens: US8891178B2/embodiment-1
- source: US8891178B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.94
- f_number: 2.8
- half_field_deg: 22.1
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 6.94 mm at f/2.8, with a half field of 22.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1805 | 1.381 | 1.507 | element 1, asphere |
| 2 | 9.4223 | 1.907 | air | asphere |
| 3 | infinity | 0.268 | air | stop |
| 4 | -2.35087 | 2.146 | 1.507 | element 2, asphere |
| 5 | -6.754 | 0.05 | air | asphere |
| 6 | 2.5953 | 2.5 | 1.507 | element 3, asphere |
| 7 | -1.79827 | 0.161 | air | asphere |
| 8 | -1.39658 | 1.857 | 1.571 | element 4, asphere |
| 9 | -4.6538 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 1 | air |  |
| 12 | infinity | 0.4 | 1.51 |  |
| 13 | infinity | 2.045 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.1117 | 1.26874E-02 | -1.38445E-04 | 6.05008E-05 | -4.82932E-07 | 0 | 0 |
| 2 | -99 | 3.67922E-02 | -5.26007E-03 | 2.00562E-03 | -2.40486E-04 | 0 | 0 |
| 4 | -0.554527 | 4.22817E-02 | -2.07262E-02 | 1.82483E-02 | -1.995E-02 | 1.22144E-02 | -3.02677E-03 |
| 5 | -2.26933 | -1.15197E-02 | -1.14195E-03 | -2.79449E-04 | 5.97993E-05 | 3.94351E-06 | -2.03893E-06 |
| 6 | -1.44882 | -1.74803E-02 | 3.02056E-03 | -8.42074E-04 | 6.37747E-05 | 0 | 0 |
| 7 | -2.35262 | 1.71266E-03 | 2.26731E-03 | -7.82895E-04 | 8.60646E-05 | 0 | 0 |
| 8 | -1.57047 | 2.606E-02 | -3.3205E-03 | 2.48366E-04 | 7.6537E-06 | 0 | 0 |
| 9 | -7.33495 | 7.09552E-03 | 5.51258E-04 | -2.34101E-04 | 1.2996E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.94 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.5 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.41 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 49.27 | mm | 0.394 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
