# Miniature camera lens, 6 elements, 7.69 mm, f/2.29

- lens: US10627603B2/embodiment-1
- source: US10627603B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.69
- f_number: 2.29
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.69 mm at f/2.29, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.774 | air | stop |
| 2 | 2.231 | 0.763 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.231 | 0.38 | air | asphere |
| 4 | 14.285 | 0.581 | 1.544 / 55.9 | element 2, asphere |
| 5 | -7.967 | 0.1 | air | asphere |
| 6 | 5.799 | 0.24 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.334 | 1.706 | air | asphere |
| 8 | 17.407 | 0.545 | 1.65 / 21.5 | element 4, asphere |
| 9 | -23.567 | 0.426 | air | asphere |
| 10 | -7.573 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.423 | 0.542 | air | asphere |
| 12 | 3.791 | 0.581 | 1.669 / 19.5 | element 6, asphere |
| 13 | 4.508 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11491 | -2.4221E-03 | 9.7935E-04 | -4.3614E-05 | 2.7521E-05 | 6.8905E-05 | 0 | 0 |
| 3 | -8.9486 | 1.337E-03 | 7.8484E-03 | -7.3867E-04 | 5.15E-04 | 4.8517E-06 | 0 | 0 |
| 4 | 57.271 | -4.4037E-03 | 1.798E-02 | -8.1722E-03 | 2.3685E-03 | -4.938E-04 | -8.212E-06 | 0 |
| 5 | -20.734 | 1.533E-02 | -9.4057E-03 | 1.9982E-03 | -1.0522E-03 | 2.6779E-04 | -4.4824E-05 | 0 |
| 6 | -90 | 2.8503E-02 | -4.8782E-02 | 4.3346E-02 | -2.023E-02 | 5.7599E-03 | -7.8516E-04 | 0 |
| 7 | -0.86281 | -3.1316E-02 | 2.3518E-02 | -9.0153E-04 | 3.0919E-03 | 1.4767E-05 | 0 | 0 |
| 8 | 90 | -5.4945E-03 | -4.2332E-02 | 3.0615E-02 | -1.3583E-02 | 2.0829E-03 | 0 | 0 |
| 9 | 89.934 | 3.7447E-02 | -9.6043E-02 | 5.6883E-02 | -1.4148E-02 | -7.0956E-04 | 7.7402E-04 | -7.6554E-05 |
| 10 | 9.4622 | 7.8493E-02 | -2.8525E-01 | 2.06E-01 | -5.4153E-02 | -1.1035E-03 | 2.7955E-03 | -3.3795E-04 |
| 11 | -2.6094 | -2.0552E-02 | -1.1144E-01 | 9.4535E-02 | -3.6176E-02 | 7.5291E-03 | -8.3919E-04 | 3.969E-05 |
| 12 | -4.3115 | -1.9047E-01 | 1.907E-01 | -1.191E-01 | 4.1983E-02 | -8.3261E-03 | 8.4022E-04 | -3.2032E-05 |
| 13 | -9.9579 | -2.0346E-01 | 1.5877E-01 | -7.5383E-02 | 2.0831E-02 | -3.2993E-03 | 2.6929E-04 | -8.3459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.69 | mm | 0.0308 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.49 | mm | 0.0759 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.47 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 26.89 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
