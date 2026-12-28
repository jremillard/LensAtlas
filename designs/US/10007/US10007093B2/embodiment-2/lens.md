# Miniature camera lens, 6 elements, 7.42 mm, f/2.5

- lens: US10007093B2/embodiment-2
- source: US10007093B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.42
- f_number: 2.5
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 7.42 mm at f/2.5, with a half field of 42.8 degrees.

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
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3 | 0.799 | 1.535 / 55.7 | element 1, asphere |
| 2 | 10.958 | 0.224 | air | asphere |
| 3 | infinity | 0.132 | air | stop |
| 4 | infinity | 0.5 | 1.614 / 25.6 | element 2, asphere |
| 5 | 5.297 | 0.1 | air | asphere |
| 6 | 5.659 | 1.384 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.882 | 0.461 | air | asphere |
| 8 | -6.18 | 0.7 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.083 | 0.122 | air | asphere |
| 10 | 177.998 | 0.96 | 1.614 / 25.6 | element 5, asphere |
| 11 | -1080.635 | 1.417 | air | asphere |
| 12 | -3.534 | 1 | 1.544 / 55.9 | element 6, asphere |
| 13 | 14.284 | 1.206 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.94786 | 2.9056E-03 | 5.0233E-04 | -6.9511E-05 | 8.1997E-05 |
| 2 | 1 | -1.3968E-03 | 3.5903E-05 | 9.2742E-04 | -2.1471E-04 |
| 4 | -1 | -1.3448E-02 | 5.8741E-03 | -1.2047E-03 | -1.7962E-04 |
| 5 | -17.964 | -9.7536E-03 | 9.73E-03 | -2.1961E-03 | 1.4001E-04 |
| 6 | -35.94 | 1.0532E-03 | -2.6107E-04 | 4.6159E-04 | -5.3815E-05 |
| 7 | -3.5869 | -9.6388E-03 | -3.0651E-03 | -7.3642E-05 | 4.0617E-05 |
| 8 | 7.2749 | 1.3827E-02 | -4.9612E-03 | 2.8827E-04 | 2.2659E-05 |
| 9 | -12.124 | -6.9523E-03 | 1.8979E-04 | 7.2456E-05 | -1.5842E-05 |
| 10 | -50 | -9.1443E-03 | -2.3912E-03 | 5.4658E-04 | -6.1468E-05 |
| 11 | -1 | -6.8927E-03 | -4.4679E-04 | 5.6184E-05 | -3.6568E-06 |
| 12 | -1.0562 | -1.1636E-02 | 3.8062E-06 | 1.5243E-05 | 2.5144E-06 |
| 13 | -1 | -8.0539E-03 | 3.8386E-04 | -1.0955E-05 | 1.5258E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.42 | mm | 0.0297 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.52 | mm | 0.0682 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.62 | mm | 0.069 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.28 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.79 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 248.88 | mm | 1.99 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.11 | mm | 0.0409 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
