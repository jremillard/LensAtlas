# Wide-angle lens, 6 elements, 2.26 mm, f/2.4

- lens: US10649179B2/embodiment-7
- source: US10649179B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.4
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.26 mm at f/2.4, with a half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.391 | 0.407 | 1.545 / 56 | element 1, asphere |
| 2 | 1.371 | 0.272 | air | asphere |
| 3 | 1.035 | 0.366 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.089 | 0.323 | air | asphere |
| 5 | infinity | 0.035 | air | stop |
| 6 | 5.594 | 0.595 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.767 | 0.25 | air | asphere |
| 8 | 33.623 | 0.849 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.215 | 0.125 | air | asphere |
| 10 | -0.62 | 0.396 | 1.66 / 20.4 | element 5, asphere |
| 11 | -1.203 | 0.124 | air | asphere |
| 12 | 1.284 | 0.639 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.203 | 0.75 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.56826 | 9.3899E-02 | -3.9778E-02 | 1.4389E-02 | -3.3355E-03 | 4.4882E-04 | -2.467E-05 | 0 |
| 2 | -0.3594 | -1.0805E-01 | 1.5211E-01 | -1.42E-01 | 6.9825E-02 | -1.5129E-02 | 0 | 0 |
| 3 | -7.2456 | 5.7017E-01 | -1.2912E+00 | 2.3374E+00 | -2.3887E+00 | 8.7873E-01 | 0 | 0 |
| 4 | -8.3313 | 3.6665E-01 | -4.2109E-01 | 2.6294E+00 | -5.3765E+00 | 5.2599E+00 | 0 | 0 |
| 6 | -11.631 | 1.152E-02 | 1.0624E-01 | -5.3765E-01 | 1.0823E+00 | -7.8266E-01 | 0 | 0 |
| 7 | -5.8671 | -2.5653E-01 | 1.4694E-02 | -4.7381E-02 | -8.2475E-02 | 7.2483E-02 | 0 | 0 |
| 8 | -12.244 | -1.0405E-01 | 4.233E-02 | -1.6955E-01 | 9.3788E-02 | -7.5502E-02 | 0 | 0 |
| 9 | -1.0555 | -7.2149E-02 | 6.07E-01 | -1.5376E+00 | 1.4797E+00 | -6.6179E-01 | 1.211E-01 | 0 |
| 10 | -2.579 | 3.1426E-02 | 2.7171E-01 | -8.7025E-01 | 7.4126E-01 | -2.0404E-01 | 0 | 0 |
| 11 | -6.0974 | 2.5724E-02 | 4.538E-02 | -3.2678E-02 | 9.4117E-03 | -4.9656E-04 | -3.9166E-04 | 6.7004E-05 |
| 12 | -1.4971 | -2.8009E-01 | 1.1712E-01 | -3.9128E-02 | 9.7782E-03 | -1.3638E-03 | 7.6227E-05 | 0 |
| 13 | -1.6803 | -1.7559E-01 | 7.3294E-02 | -2.171E-02 | 4.0404E-03 | -4.376E-04 | 2.0446E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.77 | mm | 0.158 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
