# Miniature camera lens, 5 elements, 5.5 mm, f/2.65

- lens: US10437017B2/embodiment-3
- source: US10437017B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.65
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.5 mm at f/2.65, with a half field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.474 | air | stop |
| 2 | 1.405 | 0.688 | 1.545 / 56.1 | element 1, asphere |
| 3 | 11.31 | 0.234 | air | asphere |
| 4 | -7.201 | 0.233 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.22 | 0.302 | air | asphere |
| 6 | infinity | 0.113 | air |  |
| 7 | 9.541 | 0.26 | 1.661 / 20.3 | element 3, asphere |
| 8 | 25.586 | 1.03 | air | asphere |
| 9 | 2.875 | 0.334 | 1.544 / 56 | element 4, asphere |
| 10 | 1.685 | 0.33 | air | asphere |
| 11 | 7.791 | 0.519 | 1.661 / 20.3 | element 5, asphere |
| 12 | 11.546 | 0.3 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20304 | 1.0478E-02 | 6.6188E-03 | 1.2483E-02 | -1.2065E-02 | 1.2508E-02 | 0 | 0 |
| 3 | 54.386 | -2.4039E-02 | 1.1625E-01 | -1.897E-01 | 2.0179E-01 | -9.1631E-02 | 0 | 0 |
| 4 | -57.101 | -1.2549E-02 | 2.9212E-01 | -4.8578E-01 | 4.0439E-01 | -1.7555E-01 | 0 | 0 |
| 5 | -24.084 | 4.9621E-02 | 4.542E-01 | -1.0744E+00 | 2.0228E+00 | -2.1965E+00 | 1.006E+00 | 0 |
| 7 | -55.758 | -1.9073E-01 | 2.8478E-01 | -3.3706E-01 | 5.471E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 8 | 14.67 | -1.6439E-01 | 2.4119E-01 | -2.7153E-01 | 3.8988E-01 | -2.7712E-01 | 6.7885E-02 | 0 |
| 9 | -0.70661 | -2.7477E-01 | 1.1925E-01 | -9.5767E-02 | 6.7685E-02 | -2.5468E-02 | 4.8593E-03 | -3.7726E-04 |
| 10 | -7.3296 | -1.1643E-01 | 2.0462E-02 | 2.0076E-03 | -4.7529E-03 | 2.3925E-03 | -5.5295E-04 | 4.76E-05 |
| 11 | 4.6614 | -7.1343E-02 | 3.6478E-02 | -1.2992E-02 | 2.4539E-03 | -1.8914E-04 | -4.3569E-06 | 1.068E-06 |
| 12 | 15.151 | -6.6769E-02 | 1.6753E-02 | 2.2925E-03 | -2.7912E-03 | 7.1999E-04 | -8.0934E-05 | 3.4695E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.89 | mm | 0.183 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 34.38 | mm | 0.275 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
