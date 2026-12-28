# Camera lens, 4 elements, 11.55 mm, f/2.85

- lens: US10139594B2/embodiment-1
- source: US10139594B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.55
- f_number: 2.85
- half_field_deg: 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 11.55 mm at f/2.85, with a half field of 13.8 degrees.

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
- Half field: 13.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.299 | air | stop |
| 2 | 4.607 | 2.139 | 1.545 / 56 | element 1, asphere |
| 3 | -6.264 | 0.218 | air | asphere |
| 4 | -10.123 | 2.59 | 1.639 / 23.5 | element 2, asphere |
| 5 | 9.659 | 0.499 | air | asphere |
| 6 | 10.346 | 1.013 | 1.639 / 23.3 | element 3, asphere |
| 7 | 32.494 | 0.527 | air | asphere |
| 8 | -1.866 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.918 | 0.771 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 3.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28922 | -4.7858E-03 | 6.2797E-04 | -1.8834E-03 | 1.2877E-03 | -4.9953E-04 | 9.6468E-05 | -7.2123E-06 |
| 3 | 3.7255 | -2.7359E-03 | -1.6123E-03 | 1.1079E-03 | -2.814E-04 | 4.0205E-05 | -2.6956E-06 | 0 |
| 4 | 15.031 | 7.0808E-03 | -9.6466E-04 | 1.1546E-03 | -1.5895E-04 | -2.8192E-06 | 1.3662E-06 | 0 |
| 5 | -65.107 | -3.1548E-03 | 1.1715E-03 | 6.3816E-04 | -1.0513E-04 | 9.3966E-06 | 0 | 0 |
| 6 | -90 | -4.1911E-02 | 3.1214E-03 | -4.8993E-03 | 2.6066E-03 | -7.5813E-04 | 9.9395E-05 | 0 |
| 7 | 87.701 | -4.8599E-02 | 1.8951E-02 | -6.0491E-03 | 1.1626E-03 | -1.1122E-04 | 1.5963E-06 | 0 |
| 8 | -0.27975 | 7.5987E-04 | 6.2405E-02 | -3.2223E-02 | 8.6768E-03 | -1.1925E-03 | 6.0621E-05 | 4.0831E-07 |
| 9 | 0.051928 | 1.071E-02 | 3.3931E-02 | -2.0084E-02 | 6.1153E-03 | -1.1107E-03 | 1.1212E-04 | -4.7566E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.55 | mm | 0.0462 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.35 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.12 | mm | 0.089 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
