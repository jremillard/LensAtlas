# Camera lens, 5 elements, 11.39 mm, f/2.95

- lens: US10310230B2/embodiment-4
- source: US10310230B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.39
- f_number: 2.95
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.39 mm at f/2.95, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.835 | 1.99 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.514 | -0.238 | air | asphere |
| 3 | infinity | 0.396 | air | stop |
| 4 | -3.304 | 0.23 | 1.614 / 26 | element 2, asphere |
| 5 | 7.402 | 0.693 | air | asphere |
| 6 | 3.178 | 0.503 | 1.661 / 20.3 | element 3, asphere |
| 7 | 3.797 | 0.333 | air | asphere |
| 8 | infinity | -0.218 | air |  |
| 9 | 4.477 | 2.121 | 1.661 / 20.3 | element 4, asphere |
| 10 | 8.567 | 0.743 | air | asphere |
| 11 | 21.137 | 0.627 | 1.614 / 26 | element 5, asphere |
| 12 | 6.132 | 1.26 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.798 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27774 | -1.3951E-03 | 3.7643E-04 | -2.7402E-04 | 6.0489E-05 | -7.0975E-06 | 0 | 0 |
| 2 | -5.2376 | 6.846E-03 | 8.3951E-03 | -1.3535E-02 | 6.5606E-03 | -1.4657E-03 | 1.2775E-04 | 0 |
| 4 | -1.3031 | 3.5353E-02 | -1.1655E-02 | 6.5431E-04 | 5.1757E-04 | 2.0461E-04 | -1.764E-04 | 2.7451E-05 |
| 5 | -3.8958 | -6.7959E-03 | -1.1109E-02 | 1.733E-02 | -1.0058E-02 | 3.7745E-03 | -8.8014E-04 | 9.0612E-05 |
| 6 | -6.5656 | -3.7074E-02 | 3.7409E-03 | 6.5661E-03 | -1.7311E-03 | 1.006E-04 | 1.1443E-05 | 0 |
| 7 | -0.21228 | -8.9092E-02 | 9.491E-02 | -6.4639E-02 | 2.4549E-02 | -4.6266E-03 | 3.3674E-04 | 0 |
| 9 | 1.6774 | -4.2436E-02 | 8.3301E-02 | -6.4276E-02 | 2.4118E-02 | -4.5556E-03 | 3.3211E-04 | 0 |
| 10 | 4.1255 | -5.0526E-03 | 2.218E-02 | -1.2033E-02 | 4.028E-03 | -9.0962E-04 | 1.3495E-04 | 0 |
| 11 | -0.030637 | -7.6278E-02 | 3.2145E-02 | -9.3316E-03 | 1.5195E-03 | -4.9559E-06 | 0 | 0 |
| 12 | 8.4251 | -6.8457E-02 | 2.4809E-02 | -8.6326E-03 | 1.8104E-03 | -1.7787E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.39 | mm | 0.0456 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.3 | mm | 0.178 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.77 | mm | 0.0942 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.3 | mm | 0.114 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
