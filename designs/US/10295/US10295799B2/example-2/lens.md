# Miniature camera lens, 4 elements, 6.89 mm, f/1.8

- lens: US10295799B2/example-2
- source: US10295799B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.89
- f_number: 1.8
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.89 mm at f/1.8, with a half field of 25 degrees.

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
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2189 | 3 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | -6.8992 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 5.1154 | 0.3 | air | asphere |
| 5 | infinity | 0.6784 | air | stop |
| 6 | -4.9519 | 2.8119 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -4.2607 | 0.2 | air | asphere |
| 8 | 3.6119 | 1.6 | 1.53114 / 55.44 | element 4, asphere |
| 9 | infinity | 0.2 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 3.6947 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.301282E-02 | -5.349566E-02 | 6.2747126E-02 | -4.6701208E-02 | 1.9487573E-02 | -3.9298114E-03 | 0 |
| 6 | -1 | -1.012933E-02 | 3.895073E-03 | -6.0750918E-02 | 5.2383744E-02 | -2.762396E-02 | 5.9093593E-03 | 0 |
| 7 | -1 | -1.1950963E-01 | 3.3578462E-02 | -1.1159663E-02 | 2.0327067E-02 | -1.2577927E-02 | 2.4106217E-03 | 0 |
| 8 | 0.1600226 | -8.3331235E-02 | -5.2844603E-02 | 6.8327295E-02 | -2.351166E-02 | 1.4193003E-03 | 5.2639704E-04 | 2.3953478E-05 |
| 9 | -370142.96 | 2.2410789E-02 | -5.9370939E-02 | 2.7320217E-02 | -5.8523204E-03 | 3.9001183E-04 | 4.430475E-05 | -6.6061917E-06 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.280526E-05 | -4.8311884E-07 |
| 9 | -4.0295622E-07 | 5.1459151E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.89 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
