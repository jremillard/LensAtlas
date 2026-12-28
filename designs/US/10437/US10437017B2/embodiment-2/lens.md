# Miniature camera lens, 5 elements, 6.03 mm, f/2.66

- lens: US10437017B2/embodiment-2
- source: US10437017B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.03
- f_number: 2.66
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 6.03 mm at f/2.66, with a half field of 23.7 degrees.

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
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.573 | air | stop |
| 2 | 1.429 | 0.781 | 1.545 / 56.1 | element 1, asphere |
| 3 | 13.38 | 0.397 | air | asphere |
| 4 | -5.774 | 0.23 | 1.661 / 20.3 | element 2, asphere |
| 5 | 5.052 | 0.516 | air | asphere |
| 6 | 15.505 | 0.274 | 1.661 / 20.3 | element 3, asphere |
| 7 | 184.72 | 1.015 | air | asphere |
| 8 | 11.433 | 0.27 | 1.544 / 56 | element 4, asphere |
| 9 | 2.026 | 0.33 | air | asphere |
| 10 | 100 | 0.677 | 1.661 / 20.3 | element 5, asphere |
| 11 | -12.899 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.095786 | -3.0705E-03 | -3.4447E-03 | 8.1339E-04 | 2.6667E-03 | 0 | 0 | 0 |
| 3 | -45.455 | 3.5075E-02 | -1.7403E-02 | 4.3711E-02 | -2.4649E-02 | 0 | 0 | 0 |
| 4 | -79.779 | 1.3385E-01 | -5.0082E-02 | 2.2477E-02 | -6.8779E-02 | 0 | 0 | 0 |
| 5 | -29.29 | 2.1893E-01 | 2.0624E-01 | -9.7324E-01 | 2.5916E+00 | -3.3233E+00 | 1.607E+00 | 0 |
| 6 | 10.337 | -1.0042E-01 | 1.3471E-01 | 2.1127E-01 | -2.7973E-01 | 8.3491E-02 | 0 | 0 |
| 7 | 92.13 | -9.7347E-02 | 1.9782E-01 | -9.1872E-02 | 2.5736E-01 | -2.8734E-01 | 8.9078E-02 | 0 |
| 8 | -34.532 | -4.2242E-01 | 2.2634E-01 | -4.4575E-03 | -3.7181E-02 | 1.3449E-02 | -1.5096E-03 | 0 |
| 9 | -2.769 | -4.092E-01 | 3.5876E-01 | -2.1212E-01 | 8.4023E-02 | -2.0844E-02 | 2.7576E-03 | -1.4114E-04 |
| 10 | 25.403 | -1.1153E-01 | 1.5932E-01 | -1.1464E-01 | 4.5575E-02 | -1.0216E-02 | 1.211E-03 | -5.9015E-05 |
| 11 | 13.289 | -1.4658E-01 | 1.3814E-01 | -6.6994E-02 | 1.7025E-02 | -2.1581E-03 | 1.0856E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.05 | mm | 0.0324 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.61 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.34 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
