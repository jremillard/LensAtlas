# Miniature camera lens, 4 elements, 3.44 mm, f/1.6

- lens: US10908391B2/embodiment-12
- source: US10908391B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.44
- f_number: 1.6
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces.
The focal length is 3.44 mm at f/1.6, with a half field of 36.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.861 | 0.637 | 1.582 / 30.2 | element 1, asphere |
| 2 | 6.148 | 0.132 | air | asphere |
| 3 | infinity | 0.409 | air | stop |
| 4 | -2.662 | 0.22 | 1.688 / 18.7 | element 2, asphere |
| 5 | 11.785 | 0.159 | air | asphere |
| 6 | 2.337 | 1.368 | 1.582 / 30.2 | element 3, asphere |
| 7 | -2.418 | 0.369 | air | asphere |
| 8 | 1.613 | 0.379 | 1.582 / 30.2 | element 4, asphere |
| 9 | 1.027 | 0.5 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.4424 | 3.525E-02 | 1.02E-01 | -2.9611E-01 | 5.0577E-01 | -4.83E-01 | 2.4389E-01 | -5.0957E-02 |
| 2 | -99 | 4.4761E-02 | 5.8877E-03 | -1.5033E-01 | 3.4791E-01 | -4.0052E-01 | 2.272E-01 | -5.3373E-02 |
| 4 | 3.5947 | -1.5635E-01 | 4.824E-01 | -8.6658E-01 | 1.0493E+00 | -7.5096E-01 | 2.5525E-01 | -2.0817E-02 |
| 5 | 88.509 | -3.2664E-01 | 7.2727E-01 | -1.2039E+00 | 1.3955E+00 | -1.0194E+00 | 4.1211E-01 | -6.9201E-02 |
| 6 | -1.312 | -1.9778E-01 | 3.378E-01 | -5.3007E-01 | 6.2889E-01 | -5.2125E-01 | 2.8927E-01 | -1.0186E-01 |
| 7 | -5.2982 | -1.0527E-01 | 1.0885E-01 | -8.6975E-02 | 4.8347E-02 | -1.9922E-02 | 7.1061E-03 | -1.933E-03 |
| 8 | -3.5065 | -3.2055E-01 | 1.7087E-01 | -3.0914E-02 | -4.1469E-02 | 4.2346E-02 | -1.8807E-02 | 4.6184E-03 |
| 9 | -1.639 | -3.552E-01 | 2.9134E-01 | -1.7581E-01 | 7.5773E-02 | -2.257E-02 | 4.5066E-03 | -5.7235E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 2.0471E-02 | -1.7823E-03 |
| 7 | 3.0095E-04 | -1.8792E-05 |
| 8 | -6.1348E-04 | 3.4578E-05 |
| 9 | 4.1474E-05 | -1.2966E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.38 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
