# Miniature camera lens, 4 elements, 6.7 mm, f/1.8

- lens: US10295799B2/example-5
- source: US10295799B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 1.8
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.7 mm at f/1.8, with a half field of 24.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7178 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | -4.5497 | 0.6 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.2626 | 0.4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | -5.1323 | 0.9845 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.9711 | 0.1 | air | asphere |
| 8 | 2.6952 | 0.9845 | 1.53114 / 55.44 | element 4, asphere |
| 9 | infinity | 0.2 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 4.0228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.0317518E-02 | -5.6176171E-02 | 1.0368302E-01 | -1.0766475E-01 | 5.8215157E-02 | -1.2952933E-02 | 0 |
| 6 | -1 | -2.8059435E-02 | 7.6316425E-02 | -1.6668178E-01 | 1.3927356E-01 | -6.6113234E-02 | 8.2047902E-03 | 3.3686394E-04 |
| 7 | -1 | -9.6227148E-02 | 4.3106121E-04 | 9.4335772E-03 | 9.1044415E-03 | -1.4764977E-02 | 3.272521E-03 | 5.3705053E-05 |
| 8 | 0.1600226 | -9.1611838E-02 | -9.0585039E-03 | 3.3663072E-02 | -1.7744225E-02 | 2.1039139E-03 | 3.3215051E-04 | 6.4162667E-05 |
| 9 | -4573941.2 | -2.1713754E-02 | 2.939415E-02 | -3.1919195E-02 | 5.3639453E-03 | 3.2377555E-03 | -4.0406654E-05 | -3.7748124E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 4.4418626E-04 | 2.0987693E-04 | -1.2399261E-05 | -4.2417492E-05 | -3.5757876E-05 | -4.3789714E-05 | -2.7674809E-05 |
| 7 | 1.4807411E-05 | -9.7801377E-06 | -1.1255292E-05 | -7.0888662E-06 | -2.8267316E-06 | -5.9104061E-07 | -4.7439131E-07 |
| 8 | 4.7716297E-06 | -1.7862674E-05 | 0 | 0 | 0 | 0 | 0 |
| 9 | -2.7536148E-04 | 1.3033542E-04 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | 3.208482E-06 | 4.6634626E-06 | 2.1672013E-06 | -1.4125527E-06 |
| 7 | 3.1717749E-08 | -7.3304478E-08 | -9.6322681E-09 | 1.2252155E-08 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
