# Miniature camera lens, 6 elements, 1.97 mm, f/2

- lens: US10073249B2/embodiment-2
- source: US10073249B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 1.97 mm at f/2, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.649 | 0.254 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.545 | 0.113 | air | asphere |
| 3 | infinity | -0.075 | air | stop |
| 4 | 1.242 | 0.258 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.469 | 0.094 | air | asphere |
| 6 | 1.066 | 0.18 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.044 | 0.167 | air | asphere |
| 8 | 8.351 | 0.483 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.689 | 0.07 | air | asphere |
| 10 | -0.464 | 0.281 | 1.64 / 23.3 | element 5, asphere |
| 11 | -0.566 | 0.035 | air | asphere |
| 12 | 1.109 | 0.313 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.497 | 0.4 | air | asphere |
| 14 | infinity | 0.1 | 1.517 / 64.2 |  |
| 15 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.503 | 2.1926E-02 | 3.1384E-02 | 1.9083E-01 | -5.3127E-02 | -1.6043E-02 | 0 | 0 |
| 2 | -30 | -8.526E-03 | 7.3296E-02 | 5.3906E-01 | -2.6114E-01 | -8.5207E-01 | 0 | 0 |
| 4 | -0.83839 | -1.2621E-01 | 3.5521E-01 | -3.9558E+00 | 1.391E+01 | -3.1694E+01 | -1.4193E+00 | 0 |
| 5 | 0.61458 | -9.8841E-01 | 7.2107E-01 | -5.394E+00 | 8.6788E-01 | 5.7676E-01 | -1.0239E+01 | 0 |
| 6 | -0.83409 | -1.3598E+00 | -2.6424E-01 | -5.8306E+00 | 1.4892E+01 | -3.0491E+01 | -1.7379E+01 | 0 |
| 7 | -4.1818 | -4.3285E-01 | -1.7209E+00 | 1.7604E+00 | 1.07E+01 | -5.0554E+01 | 5.3468E+01 | 0 |
| 8 | 18.506 | -1.0233E-01 | -1.2346E+00 | 4.2803E+00 | -8.5988E+00 | 1.948E-01 | 3.3765E+01 | -3.1765E+01 |
| 9 | -0.93396 | 2.2755E-01 | -1.9211E-01 | 2.0479E+00 | -7.3388E+00 | 4.8408E+00 | 1.234E+01 | 0 |
| 10 | -2.6704 | 3.2048E-01 | 3.2656E-01 | 3.378E+00 | -2.0089E+01 | 3.9138E+01 | -3.2862E+01 | 8.2948E+00 |
| 11 | -3.73 | -2.8243E-02 | 1.9418E+00 | -5.06E+00 | 8.7504E+00 | -8.6884E+00 | 3.4993E+00 | -1.2708E-01 |
| 12 | -1.1654 | -1.7204E+00 | 4.0163E+00 | -7.9344E+00 | 1.0971E+01 | -8.9379E+00 | 3.8516E+00 | -6.824E-01 |
| 13 | -4.8666 | -5.9965E-01 | 1.1662E+00 | -1.8921E+00 | 2.0176E+00 | -1.3291E+00 | 4.8737E-01 | -7.519E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.14 | mm | 0.0891 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.57 | mm | 0.0846 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.15 | mm | 0.289 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 60.47 | mm | 0.484 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.02 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 53.5807): weak steep meniscus; the value lies within
  the spread that rounding of the printed radii, thickness and index allows.
