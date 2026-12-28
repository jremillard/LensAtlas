# Miniature camera lens, 5 elements, 3.74 mm, f/2.1

- lens: US8964308B2/embodiment-10
- source: US8964308B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.1
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.1, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.687 | 0.955 | 1.566 / 61.1 | element 1, asphere |
| 3 | -2.671 | 0.03 | air | asphere |
| 4 | 4.329 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.621 | 0.517 | air | asphere |
| 6 | -8.536 | 0.443 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.498 | 0.293 | air | asphere |
| 8 | -0.794 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.071 | 0.03 | air | asphere |
| 10 | 1.912 | 1.195 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.528 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.75101 | -2.1798E-02 | -1.7622E-02 | -2.9988E-02 | -2.2769E-03 | 6.9496E-02 | -6.4597E-02 | 0 |
| 3 | -14.855 | -9.9704E-02 | 8.3973E-02 | -7.5259E-02 | -1.0867E-02 | 2.1861E-02 | -6.1056E-03 | 0 |
| 4 | -69.828 | -8.3356E-02 | 1.3018E-01 | 7.4606E-03 | -1.2309E-01 | 5.1983E-02 | 9.7156E-04 | 0 |
| 5 | -8.3041 | -1.0843E-02 | 1.0356E-02 | 1.613E-01 | -2.5639E-01 | 1.5975E-01 | -4.4114E-02 | 0 |
| 6 | -14.886 | -7.4455E-02 | -5.2009E-02 | 5.8971E-03 | 1.4065E-02 | 1.5835E-02 | 6.0382E-02 | -4.6933E-02 |
| 7 | 2.1488 | -2.2368E-02 | -3.1207E-02 | 2.2216E-02 | 3.0842E-02 | -3.3006E-03 | -2.8976E-04 | -8.8855E-04 |
| 8 | -4.0288 | -5.882E-02 | -1.7355E-02 | 1.2075E-01 | -4.8515E-02 | -7.3336E-03 | 2.8282E-03 | 8.0661E-04 |
| 9 | -0.73259 | 1.4515E-01 | -4.1681E-02 | 2.1201E-02 | 9.6387E-03 | -3.1665E-03 | -2.5993E-03 | 7.7494E-04 |
| 10 | -27.55 | -1.2783E-01 | 6.696E-02 | -4.1213E-02 | 2.1025E-02 | -5.8949E-03 | 8.2391E-04 | -4.5935E-05 |
| 11 | -6.8891 | -4.5536E-02 | 1.906E-02 | -7.9855E-03 | 2.2535E-03 | -3.9357E-04 | 3.7212E-05 | -1.4363E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.19 | mm | 0.0335 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.32 | mm | 0.0506 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.93 | mm | 0.0634 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 145.63 | mm | 1.17 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
