# Wide-angle lens, 6 elements, 2.37 mm, f/2.4

- lens: US9377605B2/embodiment-10
- source: US9377605B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 2.4
- half_field_deg: 50.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide angle optical lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.37 mm at f/2.4, with a half field of
50.1 degrees.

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
- Half field: 50.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4564 | 0.28 | 1.633 / 23.6 | element 1, asphere |
| 2 | 1.2088 | 0.36 | air | asphere |
| 3 | infinity | 0.001 | air | stop |
| 4 | 8.719 | 0.52 | 1.546 / 55.9 | element 2, asphere |
| 5 | -2.2155 | 0.07 | air | asphere |
| 6 | -21.9448 | 0.28 | 1.607 / 26.6 | element 3, asphere |
| 7 | 3.7988 | 0.08 | air | asphere |
| 8 | 4.3178 | 0.42 | 1.546 / 55.9 | element 4, asphere |
| 9 | 4.0199 | 0.16 | air | asphere |
| 10 | -12.8593 | 0.9 | 1.546 / 55.9 | element 5, asphere |
| 11 | -0.7501 | 0.03 | air | asphere |
| 12 | 1.6155 | 0.49 | 1.633 / 23.6 | element 6, asphere |
| 13 | 0.6356 | 0.41 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64 |  |
| 15 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.75 | 2.2657E-01 | 9.8238E-02 | 7.1093E-02 | 2.1943E-01 | -2.9077E-01 | 4.823E-01 | 0 |
| 2 | -5.2811 | 6.7812E-01 | -1.9647E-02 | 3.2461E-01 | 5.0957E+00 | -1.2947E+01 | 2.1066E+01 | 0 |
| 4 | -90 | -6.623E-02 | 9.0505E-01 | -1.3848E+01 | 9.5688E+01 | -3.3263E+02 | 4.485E+02 | 0 |
| 5 | -5.0705 | -4.0083E-01 | 1.062E-01 | -1.3334E-01 | -7.798E-01 | -6.74E-01 | 1.2968E-01 | 0 |
| 6 | 90 | -3.573E-01 | 3.1322E-01 | -5.1435E-01 | 4.7447E-01 | -1.2694E+00 | 4.4296E-01 | 0 |
| 7 | -29.7447 | -1.2411E-01 | 1.1921E-01 | 1.5403E-02 | -2.2539E-01 | 1.8761E-01 | -6.3128E-02 | 0 |
| 8 | -90 | -1.2766E-01 | 1.1535E-01 | -3.2095E-02 | 2.4423E-02 | -4.6993E-02 | 1.9552E-02 | 0 |
| 9 | -88.0072 | -1.402E-01 | 5.9572E-02 | -6.1393E-02 | -1.1828E-02 | 3.1236E-02 | -7.7048E-03 | 0 |
| 10 | 16.8133 | -4.4308E-02 | 1.3845E-02 | -2.0256E-02 | -1.9961E-02 | 1.1319E-02 | 1.0077E-02 | -5.1092E-03 |
| 11 | -2.7529 | -1.2598E-01 | 4.2435E-02 | 5.9256E-06 | -5.0418E-03 | 7.4289E-04 | 1.6426E-03 | -1.2961E-04 |
| 12 | -9.3934 | -1.0446E-01 | 2.9846E-02 | -4.1302E-02 | 3.1394E-02 | -5.3408E-03 | -8.7836E-03 | 5.4437E-03 |
| 13 | -3.9914 | -1.1757E-01 | 5.2044E-02 | -1.7345E-02 | 2.2571E-03 | 4.3815E-04 | -2.1561E-04 | 3.0977E-05 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | -9.876E-04 |
| 13 | -1.6411E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20 | mm | 0.16 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.2795 | mm | 0.0262 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.2221 | mm | 0.0418 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -210.7608 | mm | 1.69 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.4166 | mm | 0.0113 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.0498 | mm | 0.0164 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -5.313): printed -5.2221, the table's element gives
  -5.313.
- **Doubtful value** `f_element4` (calculated -212.542): nearly powerless element; printed -210.76
  vs -212.5.
