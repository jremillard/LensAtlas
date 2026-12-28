# Miniature camera lens, 5 elements, 8.55 mm, f/2.8

- lens: US10175458B2/embodiment-4
- source: US10175458B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.55
- f_number: 2.8
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.55 mm at f/2.8, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.513 | air | stop |
| 2 | 2.409 | 1.07 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.756 | 0.191 | air | asphere |
| 4 | -2.995 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.104 | 0.084 | air | asphere |
| 6 | 1.644 | 0.785 | 1.66 / 20.4 | element 3, asphere |
| 7 | -31.112 | 0.162 | air | asphere |
| 8 | -1.779 | 0.5 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.256 | 0.149 | air | asphere |
| 10 | 2.8 | 0.5 | 1.544 / 56 | element 5, asphere |
| 11 | 2.784 | 4.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.12591 | -8.2423E-03 | 6.7924E-03 | -5.8777E-03 | 2.1902E-03 | -3.2943E-04 | 0 |
| 3 | -2.808 | 3.1695E-02 | 5.5186E-02 | -1.082E-01 | 7.5407E-02 | -2.4094E-02 | 2.9176E-03 |
| 4 | 0.9691 | 2.0831E-01 | -1.5136E-01 | 3.7095E-02 | 1.9042E-02 | -1.3248E-02 | 2.1559E-03 |
| 5 | -1.3401 | 7.3958E-02 | -9.046E-02 | 2.2936E-02 | 1.0376E-02 | -6.0129E-03 | 4.5728E-04 |
| 6 | -0.33811 | -1.1491E-01 | 4.1347E-02 | -3.9655E-03 | -3.4758E-02 | 2.7014E-02 | -5.7006E-03 |
| 7 | -90 | -5.6589E-02 | -2.1011E-02 | 1.2841E-01 | -1.5851E-01 | 8.4918E-02 | -1.5999E-02 |
| 8 | -0.77648 | 1.7107E-01 | -6.539E-02 | 7.3109E-02 | -1.0005E-01 | 6.403E-02 | -1.4388E-02 |
| 9 | 0.47175 | 1.1975E-01 | 6.4772E-02 | -1.3807E-01 | 1.0666E-01 | -4.3274E-02 | 7.9497E-03 |
| 10 | -19.896 | -7.3974E-02 | 1.3379E-02 | -4.4419E-02 | 5.5908E-02 | -3.4803E-02 | 8.4764E-03 |
| 11 | -22.382 | -3.0675E-02 | -5.2949E-02 | 6.658E-02 | -4.3533E-02 | 1.4433E-02 | -1.9149E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.55 | mm | 0.0342 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 89.56 | mm | 0.716 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
