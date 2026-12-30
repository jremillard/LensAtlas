# Miniature camera lens, 5 elements, 4.942 mm, f/2.01

- lens: US8908289B2/example-8
- source: US8908289B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.942
- f_number: 2.01
- half_field_deg: 25.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.942 mm at
f/2.01, with a half field of 25.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1068 | 0.6 | 1.6317 / 23.3 | element 1, asphere |
| 2 | -11.7019 | 0.2 | air | asphere |
| 3 | 1.7034 | 1.427 | 1.5311 / 55.3 | element 2, asphere |
| 4 | -11.2437 | 0.35 | air | asphere |
| 5 | infinity | 0.263 | air | stop |
| 6 | -2.1652 | 0.508 | 1.6317 / 23.3 | element 3, asphere |
| 7 | 658.4209 | 0.336 | air | asphere |
| 8 | 2.5071 | 0.683 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 42.2287 | 0.613 | air | asphere |
| 10 | -8.3069 | 0.516 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 3.3057 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6100033 | 0 | 2.333229E-02 | 0 | -2.290774E-03 | 0 | -1.226842E-04 | 0 |
| 2 | -1.1858954 | 0 | 2.77063E-02 | 0 | -9.39739E-04 | 0 | -1.342802E-04 | 0 |
| 3 | -0.4095078 | -3.55107E-03 | 9.750398E-03 | -4.480356E-03 | 4.491641E-03 | 3.19369E-03 | -1.277577E-02 | 2.214175E-04 |
| 4 | 0.00000899999999993 | -7.894105E-03 | -6.131428E-03 | -4.863263E-03 | 1.044505E-02 | 5.967595E-03 | 4.178053E-05 | -4.074298E-03 |
| 6 | -0.93767572 | 0 | -2.284615E-02 | 0 | 9.551314E-02 | 0 | -6.226576E-02 | 0 |
| 7 | -0.8160796 | 0 | -8.308892E-02 | 0 | 1.694078E-01 | 0 | -1.205523E-01 | 0 |
| 8 | -0.390168 | 0 | -1.328684E-01 | 0 | 7.82898E-02 | 0 | -4.282315E-02 | 0 |
| 9 | -0.9999947 | 0 | -2.112957E-02 | 0 | -1.633804E-02 | 0 | 1.59433E-02 | 0 |
| 10 | -36.00001 | 0 | -1.659958E-01 | 0 | 4.824229E-02 | 0 | -4.288711E-03 | 0 |
| 11 | -26.70001 | 0 | -8.289319E-02 | 0 | 1.242663E-02 | 0 | -4.426176E-04 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -8.751085E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.187536E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.59863E-02 | -1.90633E-04 | -1.075651E-02 | -3.273244E-04 | 3.855997E-03 | 3.072908E-04 | -6.990176E-04 |
| 4 | -1.413633E-03 | 1.155507E-04 | 5.806046E-04 | -2.775073E-04 | 1.568898E-04 | 0 | 0 |
| 6 | -2.913303E-02 | 0 | 2.851767E-02 | 0 | 8.952182E-02 | 0 | -9.9263E-02 |
| 7 | 7.983123E-02 | 0 | -2.944448E-02 | 0 | -8.160941E-03 | 0 | 6.302686E-03 |
| 8 | 9.522967E-03 | 0 | 1.656872E-03 | 0 | -1.244773E-03 | 0 | -8.422829E-05 |
| 9 | -4.583704E-03 | 0 | -1.310706E-03 | 0 | 8.568111E-04 | 0 | -1.329612E-04 |
| 10 | -5.561116E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.858556E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.942 | mm | 0.0198 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
