# Miniature camera lens, 5 elements, 4.17 mm, f/2.45

- lens: US9151931B1/embodiment-3
- source: US9151931B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.45
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.17 mm at f/2.45, with a half field of 34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.277 | air | stop |
| 2 | 1.495 | 0.481 | 1.535 / 56.3 | element 1, asphere |
| 3 | -43.564 | 0.11 | air | asphere |
| 4 | 5.006 | 0.24 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.69 | 0.547 | air | asphere |
| 6 | -8.663 | 1.021 | 1.535 / 56.3 | element 3, asphere |
| 7 | -7.893 | 0.272 | air | asphere |
| 8 | 1.853 | 0.4 | 1.544 / 55.8 | element 4, asphere |
| 9 | 15.385 | 0.591 | air | asphere |
| 10 | -2.071 | 0.4 | 1.535 / 56.3 | element 5, asphere |
| 11 | 5.573 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.31559 | 4.5787E-04 | 1.1007E-02 | -4.9525E-03 | 1.1544E-02 | -3.6632E-03 | 3.732E-02 | -3.0663E-02 |
| 3 | 90 | 1.087E-02 | 5.2397E-02 | -2.0126E-02 | -7.5623E-02 | 8.4265E-02 | 5.7021E-02 | -1.1318E-01 |
| 4 | -90 | -2.3916E-02 | 7.1763E-02 | -3.3714E-02 | -1.2212E-01 | -1.559E-02 | 3.3957E-01 | -3.3263E-01 |
| 5 | -2.1952 | -3.9144E-02 | 1.9616E-01 | -1.1029E-01 | -3.8904E-02 | 1.4312E-01 | -4.4844E-02 | -2.1569E-02 |
| 6 | 28.255 | -9.7931E-02 | 1.4339E-01 | -4.8213E-01 | 9.1448E-01 | -1.0105E+00 | 5.9194E-01 | -1.335E-01 |
| 7 | 24.024 | -2.9503E-01 | 2.535E-01 | -2.4208E-01 | 1.784E-01 | -8.7256E-02 | 2.3927E-02 | -2.7445E-03 |
| 8 | -7.2128 | -6.6752E-02 | 4.3259E-02 | -8.5244E-02 | 5.259E-02 | -2.0285E-02 | 4.4273E-03 | -3.2802E-04 |
| 9 | 4.8697 | 6.5691E-02 | -3.621E-02 | -1.7648E-02 | 1.5768E-02 | -3.9948E-03 | 3.7682E-04 | -6.052E-06 |
| 10 | -0.30778 | -5.6704E-02 | 3.9936E-02 | 1.5561E-02 | -1.3025E-02 | 3.3856E-03 | -4.0521E-04 | 1.9181E-05 |
| 11 | 3.4082 | -1.0689E-01 | 3.3711E-02 | -6.2726E-03 | -9.6255E-04 | 7.2812E-04 | -1.2053E-04 | 6.5071E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.15 | mm | 0.0332 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 113.52 | mm | 0.908 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.77 | mm | 0.0222 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
