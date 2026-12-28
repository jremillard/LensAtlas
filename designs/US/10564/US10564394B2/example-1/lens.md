# Wide-angle lens, 6 elements, 1.74 mm, f/2.42

- lens: US10564394B2/example-1
- source: US10564394B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2.42
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 1.74 mm at f/2.42, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.772 | 0.288 | 1.5443 / 55.86 | element 1, asphere |
| 2 | 1.205 | 0.436 | air | asphere |
| 3 | infinity | 0.092 | air | stop |
| 4 | 1.634 | 0.515 | 1.5443 / 55.86 | element 2, asphere |
| 5 | -1.547 | 0.149 | air | asphere |
| 6 | -9.053 | 0.21 | 1.651 / 21.52 | element 3, asphere |
| 7 | 3.195 | 0.105 | air | asphere |
| 8 | -4.335 | 0.782 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -0.632 | 0.035 | air | asphere |
| 10 | -1.991 | 0.31 | 1.6391 / 23.25 | element 5, asphere |
| 11 | -3.546 | 0.05 | air | asphere |
| 12 | 1.778 | 0.44 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.742 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.40403E-01 | -4.84282E-01 | 4.15053E-01 | -1.52367E-01 | -4.6147E-03 | 0 | 0 |
| 2 | 2.83986 | 5.83114E-01 | 6.00713E-01 | -6.67438E+00 | 1.90574E+01 | -1.21594E+01 | 0 | 0 |
| 4 | 2.4791 | 2.74129E-02 | -3.75983E-01 | 9.66005E-01 | -1.92308E+00 | 0 | 0 | 0 |
| 5 | 0 | -6.26256E-01 | 8.49792E-01 | -1.12126E+00 | 4.11207E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.60329E+00 | 5.38048E-01 | 4.19575E+00 | -1.29396E+01 | 1.33176E+01 | 0 | 0 |
| 7 | 0.761528 | -8.70183E-01 | 1.37465E+00 | -1.57055E+00 | 8.56445E-01 | -1.49455E-02 | 0 | 0 |
| 8 | 0 | 1.74741E-01 | -8.87073E-02 | 2.58502E-01 | -1.8712E+00 | 2.88222E+00 | -1.4768E+00 | 0 |
| 9 | -2.32485 | -2.68765E-01 | 1.79338E-01 | 1.00372E+00 | -3.44653E+00 | 5.02706E+00 | -3.86363E+00 | 1.30044E+00 |
| 10 | 0 | 1.36592E-01 | 7.22718E-01 | -1.89771E+00 | 1.99535E+00 | -1.31341E+00 | 5.11826E-01 | -8.3263E-02 |
| 11 | 0 | 1.83882E-01 | 3.28525E-01 | -9.50716E-01 | 9.08022E-01 | -4.35087E-01 | 1.05641E-01 | -1.04117E-02 |
| 12 | 0 | -2.39767E-01 | -5.10307E-03 | 2.89054E-03 | 6.15432E-02 | -4.75942E-02 | 1.36563E-02 | -1.45718E-03 |
| 13 | -4.09446 | -2.00244E-01 | 1.09283E-01 | -4.51186E-02 | 9.70167E-03 | -1.97692E-04 | -2.96542E-04 | 3.63276E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.29 | mm | 0.0103 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.9 deg | 2.49 | mm | 0.0498 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
