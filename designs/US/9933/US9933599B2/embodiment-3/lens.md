# Miniature camera lens, 5 elements, 3.307 mm, f/1.8

- lens: US9933599B2/embodiment-3
- source: US9933599B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.307
- f_number: 1.8
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.307 mm at
f/1.8, with a half field of 41 degrees.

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
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284757 | air | stop |
| 2 | 1.57756 | 0.467092 | 1.565 / 58 | element 1, asphere |
| 3 | 4.65171 | 0.503225 | air | asphere |
| 4 | -3.49374 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.77928 | 0.05 | air | asphere |
| 6 | 20.91063 | 0.20003 | 1.65 / 21.4 | element 3, asphere |
| 7 | 71.25533 | 0.162829 | air | asphere |
| 8 | -1.91443 | 0.815285 | 1.565 / 58 | element 4, asphere |
| 9 | -0.81537 | 0.05 | air | asphere |
| 10 | 4.26004 | 0.465976 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.91754 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.835563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.242942 | 3.94086E-03 | 6.31445E-02 | -1.24703E-01 | 6.7518E-02 | 7.68823E-02 | -9.91888E-02 |
| 3 | 7.435617 | -7.66967E-03 | -4.83239E-02 | 2.24119E-02 | -1.22163E-02 | -7.73688E-02 | 2.92936E-02 |
| 4 | 4.258592 | -1.32467E-01 | 6.1005E-02 | -3.08459E-02 | -6.74288E-02 | -4.13438E-02 | 1.17991E-01 |
| 5 | 6.963706 | -1.03803E-01 | 9.1569E-02 | 2.16358E-02 | -8.312E-02 | -2.37176E-02 | 3.20691E-02 |
| 6 | -39.722548 | -9.51757E-02 | -4.55078E-02 | -8.99712E-02 | 8.25352E-02 | -8.22861E-02 | -1.05292E-02 |
| 7 | -50 | -3.9346E-02 | -3.30916E-02 | -8.50137E-03 | -7.02503E-03 | -2.06791E-03 | 1.59457E-02 |
| 8 | -1.593572 | 3.11314E-02 | 8.37186E-02 | -2.59145E-02 | -1.41505E-02 | 1.38878E-02 | -3.4548E-03 |
| 9 | -3.517545 | -8.51546E-02 | 2.2314E-03 | 2.13522E-02 | 6.06075E-04 | -2.77064E-03 | 5.79091E-04 |
| 10 | 6.428681 | -1.31708E-01 | -1.13668E-02 | 7.11325E-03 | -3.48381E-04 | -1.79266E-04 | -6.29502E-04 |
| 11 | -6.762979 | -7.98348E-02 | 1.75843E-02 | -3.52826E-03 | 6.9671E-05 | 7.67532E-05 | -1.57027E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.30692 | mm | 0.0132 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.99229 | mm | 0.0319 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -97.6235 | mm | 0.781 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 45.083 | mm | 0.361 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.97571 | mm | 0.0158 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.10227 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 45.4609): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
