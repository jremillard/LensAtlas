# Miniature camera lens, 6 elements, 7.43 mm, f/2.29

- lens: US10627603B2/embodiment-2
- source: US10627603B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.43
- f_number: 2.29
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.43 mm at f/2.29, with a half field of 21.4 degrees.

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
- Half field: 21.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.774 | air | stop |
| 2 | 2.12 | 0.728 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.688 | 0.372 | air | asphere |
| 4 | 14.497 | 0.472 | 1.544 / 55.9 | element 2, asphere |
| 5 | -7.858 | 0.1 | air | asphere |
| 6 | 5.07 | 0.401 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.193 | 1.857 | air | asphere |
| 8 | 16.344 | 0.731 | 1.639 / 23.5 | element 4, asphere |
| 9 | 9.035 | 0.309 | air | asphere |
| 10 | -16.229 | 0.22 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.505 | 0.16 | air | asphere |
| 12 | 3.42 | 0.781 | 1.669 / 19.5 | element 6, asphere |
| 13 | -87.184 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.616 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.070564 | -2.0553E-03 | 1.5306E-03 | 8.225E-05 | -1.19E-05 | 7.0417E-05 | 0 | 0 |
| 3 | -6.811 | 2.4609E-03 | 8.7108E-03 | -9.3784E-04 | 4.047E-04 | -5.5779E-05 | 0 | 0 |
| 4 | 48.477 | -3.6753E-03 | 1.7108E-02 | -8.2831E-03 | 2.1802E-03 | -4.6561E-04 | 4.7249E-05 | 0 |
| 5 | -21.01 | 1.583E-02 | -8.392E-03 | 2.5236E-03 | -8.7586E-04 | 2.8334E-04 | -6.1466E-05 | 0 |
| 6 | -90 | 5.6476E-02 | -1.0298E-01 | 1.0206E-01 | -6.1202E-02 | 2.1328E-02 | -3.3648E-03 | 0 |
| 7 | -1.173 | -2.5498E-02 | 1.3918E-02 | 3.5532E-03 | 1.8913E-03 | -8.2129E-04 | 0 | 0 |
| 8 | 90 | -3.669E-02 | -1.8283E-02 | 1.2511E-02 | -5.6473E-03 | 6.8904E-04 | 0 | 0 |
| 9 | -35.787 | -6.0971E-03 | -5.3878E-02 | 1.4766E-02 | 6.5814E-03 | -5.1108E-03 | 1.0641E-03 | -6.8372E-05 |
| 10 | 64.205 | -9.5719E-02 | 2.7141E-02 | -5.9179E-02 | 6.1682E-02 | -2.7302E-02 | 5.4856E-03 | -4.1261E-04 |
| 11 | -19.837 | -1.5565E-01 | 1.0287E-01 | -5.1997E-02 | 1.7757E-02 | -3.7951E-03 | 4.4959E-04 | -2.2406E-05 |
| 12 | -4.3115 | -1.5012E-01 | 1.1666E-01 | -6.3328E-02 | 1.7361E-02 | -2.1978E-03 | 8.5373E-05 | 2.7683E-06 |
| 13 | -9.9579 | -3.9968E-02 | 1.8029E-02 | -8.9128E-03 | 1.6477E-03 | 1.6165E-05 | -3.2806E-05 | 2.3864E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.43 | mm | 0.0297 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.44 | mm | 0.0755 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.92 | mm | 0.263 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
