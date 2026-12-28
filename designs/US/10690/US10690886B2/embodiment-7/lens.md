# Miniature camera lens, 7 elements, 3.93 mm, f/1.7

- lens: US10690886B2/embodiment-7
- source: US10690886B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.7
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 3.93 mm at f/1.7, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop |
| 2 | 1.779 | 0.624 | 1.545 / 56 | element 1, asphere |
| 3 | 32.824 | 0.03 | air | asphere |
| 4 | 5.957 | 0.23 | 1.615 / 24.4 | element 2, asphere |
| 5 | 2.915 | 0.214 | air | asphere |
| 6 | 31.062 | 0.25 | 1.66 / 20.3 | element 3, asphere |
| 7 | 9.128 | 0.16 | air | asphere |
| 8 | 6.924 | 0.489 | 1.544 / 55.9 | element 4, asphere |
| 9 | 106.536 | 0.098 | air | asphere |
| 10 | 1306.401 | 0.3 | 1.66 / 20.3 | element 5, asphere |
| 11 | 6.454 | 0.187 | air | asphere |
| 12 | 12.253 | 0.609 | 1.553 / 48 | element 6, asphere |
| 13 | -1.292 | 0.308 | air | asphere |
| 14 | -4.537 | 0.379 | 1.517 / 56 | element 7, asphere |
| 15 | 1.379 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.26229 | -1.2609E-02 | 2.2305E-02 | -6.4315E-02 | 7.9848E-02 | -5.1773E-02 | 1.2874E-02 | 0 |
| 3 | 81.123 | -7.3075E-02 | 1.3663E-01 | -1.1339E-01 | 3.805E-02 | 2.1952E-04 | 0 | 0 |
| 4 | 12.442 | -1.2224E-01 | 1.2329E-01 | 9.7475E-03 | -1.8032E-01 | 1.7624E-01 | -5.5925E-02 | 0 |
| 5 | -10.294 | -1.8418E-02 | -5.5858E-02 | 9.3473E-02 | -1.6546E-01 | 8.3699E-02 | -1.0052E-02 | 0 |
| 6 | -99 | -5.8469E-02 | -4.9344E-02 | 2.3847E-02 | -4.6592E-02 | 3.1748E-02 | 0 | 0 |
| 7 | -6.6852 | -7.2883E-02 | 1.3097E-02 | -3.4711E-02 | 6.576E-02 | -1.8386E-02 | 0 | 0 |
| 8 | 31.707 | -8.291E-02 | -4.575E-02 | 1.1651E-02 | -1.4375E-02 | 1.3364E-02 | -7.2932E-03 | 0 |
| 9 | -99 | -9.0886E-03 | -5.2905E-01 | 1.1773E+00 | -1.6196E+00 | 1.303E+00 | -5.6E-01 | 9.784E-02 |
| 10 | 90 | -1.2564E-01 | -4.3334E-01 | 9.9843E-01 | -1.0225E+00 | 5.3312E-01 | -1.1634E-01 | 0 |
| 11 | -11.022 | -1.4525E-01 | -1.959E-01 | 3.9645E-01 | -2.856E-01 | 9.2536E-02 | -1.0542E-02 | 0 |
| 12 | 58.876 | -7.6552E-03 | -5.9715E-02 | -1.7537E-01 | 3.2402E-01 | -2.3458E-01 | 7.9753E-02 | -1.0341E-02 |
| 13 | -7.1833 | -1.1451E-01 | 2.2912E-01 | -3.3446E-01 | 2.4909E-01 | -9.3995E-02 | 1.7581E-02 | -1.3093E-03 |
| 14 | -8.6761 | -1.2124E-01 | -1.8359E-02 | 5.2933E-02 | -2.1264E-02 | 3.9252E-03 | -3.5559E-04 | 1.2752E-05 |
| 15 | -7.6176 | -1.0995E-01 | 5.5603E-02 | -1.9546E-02 | 4.4756E-03 | -6.5033E-04 | 5.3472E-05 | -1.8363E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.55 | mm | 0.0764 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.67 | mm | 0.157 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.59 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.83 | mm | 0.0786 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
