# Wide-angle lens, 6 elements, 2.32 mm, f/2.4

- lens: US9377605B2/embodiment-7
- source: US9377605B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.4
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide angle optical lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.32 mm at f/2.4, with a half field of
50.7 degrees.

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
- Half field: 50.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5845 | 0.3 | 1.633 / 23.6 | element 1, asphere |
| 2 | 1.306 | 0.3 | air | asphere |
| 3 | infinity | 0.009 | air | stop |
| 4 | 16.054 | 0.5 | 1.546 / 55.9 | element 2, asphere |
| 5 | -1.4885 | 0.03 | air | asphere |
| 6 | -4.6927 | 0.28 | 1.607 / 26.6 | element 3, asphere |
| 7 | 3.4887 | 0.08 | air | asphere |
| 8 | 8.5597 | 0.52 | 1.546 / 55.9 | element 4, asphere |
| 9 | -21.8717 | 0.15 | air | asphere |
| 10 | -3.6726 | 0.87 | 1.546 / 55.9 | element 5, asphere |
| 11 | -0.761 | 0.03 | air | asphere |
| 12 | 1.294 | 0.46 | 1.633 / 23.6 | element 6, asphere |
| 13 | 0.5896 | 0.46 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64 |  |
| 15 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.783 | 2.5761E-01 | 5.1068E-02 | 2.0377E-01 | 8.9222E-02 | -5.1834E-01 | 9.803E-01 | 0 |
| 2 | -6.8391 | 7.1777E-01 | -1.0161E-01 | 6.9758E-01 | 5.7219E+00 | -1.9247E+01 | 4.0128E+01 | 0 |
| 4 | -90 | -8.6107E-02 | 8.2461E-01 | -1.2984E+01 | 9.4501E+01 | -3.552E+02 | 5.153E+02 | 0 |
| 5 | 0.922 | -8.6392E-02 | -1.7105E-01 | -1.5006E-01 | -7.0626E-01 | -2.4378E+00 | 2.1016E+00 | 0 |
| 6 | 14.9787 | -2.2526E-01 | 2.5461E-01 | -5.3153E-01 | 1.9444E-01 | -2.4506E+00 | 2.8406E+00 | 0 |
| 7 | -51.8261 | -9.8955E-02 | 1.1107E-01 | -5.3378E-03 | -2.1776E-01 | 2.1466E-01 | -8.4024E-02 | 0 |
| 8 | -17.0032 | -1.0146E-01 | 1.0763E-01 | -2.8713E-02 | 2.5466E-02 | -4.7849E-02 | 1.9519E-02 | 0 |
| 9 | 90 | -1.2115E-01 | 5.3187E-02 | -4.58E-02 | -4.03E-03 | 2.9359E-02 | -1.2235E-02 | 0 |
| 10 | -55.661 | -1.102E-01 | 2.0188E-02 | -1.4267E-02 | -2.715E-02 | 1.7017E-02 | 1.3235E-02 | -1.0527E-02 |
| 11 | -2.7239 | -1.3449E-01 | 3.3613E-02 | -4.6607E-03 | -6.3864E-03 | -9.7244E-04 | 1.9294E-03 | 4.707E-04 |
| 12 | -6.0822 | -1.1543E-01 | 4.0408E-02 | -4.5544E-02 | 3.2087E-02 | -5.2266E-03 | -8.8297E-03 | 5.4265E-03 |
| 13 | -3.5101 | -1.2208E-01 | 5.6119E-02 | -1.93E-02 | 2.609E-03 | 4.5725E-04 | -2.2355E-04 | 3.0121E-05 |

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
| 12 | -9.6444E-04 |
| 13 | -1.4485E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20 | mm | 0.16 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.5116 | mm | 0.0201 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.2361 | mm | 0.0259 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.2974 | mm | 0.0904 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.5848 | mm | 0.0127 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.2731 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
