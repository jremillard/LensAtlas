# Camera lens, 5 elements, 11.2 mm, f/3.05

- lens: US10545315B2/embodiment-12
- source: US10545315B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.2
- f_number: 3.05
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.2 mm at f/3.05, with a half field of 14.6 degrees.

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
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.515 | air | stop |
| 2 | 3.117 | 1.797 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.595 | 0.091 | air | asphere |
| 4 | -4.133 | 0.4 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.427 | 0.592 | air | asphere |
| 6 | 3.431 | 1.73 | 1.661 / 20.3 | element 3, asphere |
| 7 | -29.602 | 0.1 | air | asphere |
| 8 | infinity | 0.397 | air |  |
| 9 | -5.474 | 0.4 | 1.661 / 20.3 | element 4, asphere |
| 10 | -10.858 | 0.403 | air | asphere |
| 11 | -28.112 | 0.416 | 1.584 / 28.2 | element 5, asphere |
| 12 | 7.735 | 1.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.142 | -2.7752E-03 | -4.4477E-04 | -2.974E-04 | 7.9753E-05 | -1.5365E-05 | 0 |
| 3 | 11.232 | 4.4174E-02 | -3.3846E-02 | 1.3921E-02 | -3.3678E-03 | 3.6462E-04 | 0 |
| 4 | -7.3954 | 5.9992E-02 | -4.285E-02 | 1.9032E-02 | -5.1143E-03 | 5.9261E-04 | 0 |
| 5 | -21.248 | 4.2334E-02 | -8.1557E-03 | 5.5814E-05 | 2.6845E-03 | -1.4587E-03 | 2.3195E-04 |
| 6 | 2.2035 | -3.1541E-02 | 9.8372E-03 | -3.9765E-03 | 1.3675E-03 | -2.6545E-04 | 2.3058E-06 |
| 7 | -99 | -4.0984E-02 | 6.892E-03 | 3.0414E-03 | -1.1585E-03 | 8.312E-05 | 0 |
| 9 | 7.9758 | 6.2113E-03 | -9.6191E-03 | 1.6246E-02 | -9.6065E-03 | 2.056E-03 | -1.5047E-04 |
| 10 | -59.177 | 5.509E-02 | -1.3369E-02 | 1.6459E-02 | -1.1937E-02 | 3.2755E-03 | -3.1772E-04 |
| 11 | -10.525 | -4.7559E-02 | 8.3095E-03 | 8.8778E-03 | -8.5198E-03 | 2.8986E-03 | -3.7842E-04 |
| 12 | -15.077 | -7.0788E-02 | 2.4295E-02 | -7.9708E-03 | 1.4076E-03 | -1.3844E-04 | 6.0067E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.2 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.31 | mm | 0.0345 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.75 | mm | 0.038 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.22 | mm | 0.138 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.34 | mm | 0.0827 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
