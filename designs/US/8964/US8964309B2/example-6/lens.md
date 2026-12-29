# Miniature camera lens, 5 elements, 3.74 mm

- lens: US8964309B2/example-6
- source: US8964309B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.2
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.74 mm, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.22 | air | stop |
| 2 | 1.8 | 0.48 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -14.276 | 0.12 | air | asphere |
| 4 | infinity | 0.3 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.507 | 0.32 | air | asphere |
| 6 | 3.034 | 0.42 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 8.897 | 0.64 | air | asphere |
| 8 | -8.753 | 0.52 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.1 | 0.4 | air | asphere |
| 10 | -2.34 | 0.31 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 1.69 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.067 | -3.50455E-04 | 8.68103E-04 | 8.13173E-03 | 5.69973E-03 | 0 | 0 |
| 3 | 0 | 8.62722E-03 | 1.34334E-01 | -1.8721E-01 | 1.01351E-01 | 0 | 0 |
| 4 | 0 | -5.94061E-02 | 3.07008E-01 | -4.35985E-01 | 2.06172E-01 | 0 | 0 |
| 5 | -17.833 | 1.09434E-02 | 1.59267E-01 | -2.14241E-01 | 7.38729E-02 | 7.20984E-03 | 0 |
| 6 | -42.997 | 2.22929E-02 | -1.30598E-01 | 1.26249E-01 | -3.38963E-02 | -3.04189E-03 | 0 |
| 7 | -0.996 | -9.07469E-02 | 2.63975E-02 | -5.99227E-02 | 4.26996E-02 | -1.4467E-03 | 0 |
| 8 | 0 | -4.69184E-02 | 4.17564E-03 | 1.75578E-02 | -2.83279E-02 | 7.97082E-03 | 0 |
| 9 | -4.1 | -9.99272E-02 | 7.52981E-02 | -2.13141E-02 | 4.10666E-03 | -5.47711E-04 | 0 |
| 10 | -6.58 | -7.55503E-02 | 2.32771E-02 | 3.40373E-04 | -7.7985E-04 | 9.01527E-05 | -2.69832E-06 |
| 11 | -12.889 | -6.87856E-02 | 2.63312E-02 | -8.77805E-03 | 1.7335E-03 | -2.05936E-04 | 1.14642E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
