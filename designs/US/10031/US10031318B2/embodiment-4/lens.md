# Miniature camera lens, 6 elements, 4.6 mm, f/2.05

- lens: US10031318B2/embodiment-4
- source: US10031318B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.05
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.6 mm at f/2.05, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.376 | air | stop |
| 2 | 1.727 | 0.644 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.485 | 0.062 | air | asphere |
| 4 | 13.486 | 0.26 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.403 | 0.259 | air | asphere |
| 6 | infinity | 0.031 | air |  |
| 7 | 11.521 | 0.532 | 1.544 / 55.9 | element 3, asphere |
| 8 | 18.813 | 0.416 | air | asphere |
| 9 | 6.502 | 0.34 | 1.639 / 23.3 | element 4, asphere |
| 10 | 4.341 | 0.302 | air | asphere |
| 11 | 2.647 | 0.51 | 1.544 / 55.9 | element 5, asphere |
| 12 | 5.302 | 0.293 | air | asphere |
| 13 | 2.85 | 0.555 | 1.514 / 56.8 | element 6, asphere |
| 14 | 1.495 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3617 | -1.6712E-02 | 1.8997E-02 | -4.7741E-02 | 3.2878E-02 | -7.7486E-03 | -5.0674E-03 | 0 |
| 3 | -42.095 | -8.3989E-02 | 1.1837E-01 | -1.3176E-01 | 1.1851E-01 | -8.4491E-02 | 2.3543E-02 | 0 |
| 4 | 26.816 | -1.157E-01 | 2.2639E-01 | -2.3589E-01 | 2.0044E-01 | -1.1378E-01 | 3.0114E-02 | 0 |
| 5 | -88.743 | 7.0987E-02 | -8.1657E-02 | 1.9306E-01 | -2.0076E-01 | 1.0992E-01 | -1.5623E-02 | 0 |
| 7 | -20.842 | -7.4264E-02 | -6.9909E-03 | 2.2655E-02 | -4.9203E-02 | 3.8811E-02 | 9.4417E-04 | 0 |
| 8 | 17.641 | -5.7378E-02 | 2.4054E-03 | 1.4352E-02 | -8.6507E-02 | 1.2582E-01 | -7.6133E-02 | 1.9078E-02 |
| 9 | 4.407 | -1.0738E-01 | 8.7512E-02 | -5.865E-02 | 6.4362E-03 | 1.4098E-03 | -1.2081E-04 | 0 |
| 10 | -21.784 | -1.1871E-01 | 5.9289E-02 | 1.6128E-02 | -4.357E-02 | 2.2124E-02 | -4.6176E-03 | 3.4609E-04 |
| 11 | -10.272 | 4.1893E-02 | -1.2308E-01 | 6.8068E-02 | -1.7152E-02 | -4.8239E-04 | 9.5646E-04 | -1.12E-04 |
| 12 | -90 | 1.1118E-01 | -1.5302E-01 | 8.4993E-02 | -2.8556E-02 | 5.7259E-03 | -6.238E-04 | 2.8238E-05 |
| 13 | -2.0868 | -2.5018E-01 | 9.9955E-02 | -2.1541E-02 | 2.8356E-03 | -2.2784E-04 | 1.038E-05 | -2.08E-07 |
| 14 | -5.7879 | -1.176E-01 | 4.267E-02 | -1.0239E-02 | 1.6377E-03 | -1.7053E-04 | 1.0332E-05 | -2.6823E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.02 | mm | 0.0802 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 53.3 | mm | 0.426 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.78 | mm | 0.174 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.1 | mm | 0.0728 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.11 | mm | 0.0569 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
