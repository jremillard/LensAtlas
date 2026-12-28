# Camera lens, 5 elements, 12.02 mm, f/2.95

- lens: US10310230B2/embodiment-3
- source: US10310230B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 2.95
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.02 mm at f/2.95, with a half field of 13.4 degrees.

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
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop |
| 2 | 4.447 | 2.313 | 1.545 / 56.1 | element 1, asphere |
| 3 | -4.542 | 0.133 | air | asphere |
| 4 | -3.078 | 0.319 | 1.614 / 26 | element 2, asphere |
| 5 | 9.38 | 0.753 | air | asphere |
| 6 | 3.154 | 0.521 | 1.661 / 20.3 | element 3, asphere |
| 7 | 3.493 | 0.411 | air | asphere |
| 8 | infinity | -0.302 | air |  |
| 9 | 3.896 | 2.021 | 1.661 / 20.3 | element 4, asphere |
| 10 | 6.845 | 0.692 | air | asphere |
| 11 | 21.391 | 0.527 | 1.614 / 26 | element 5, asphere |
| 12 | 6.385 | 1.26 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 3.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44904 | -2.0358E-03 | 5.4692E-04 | -2.9099E-04 | 4.3871E-05 | -3.4661E-06 | 0 | 0 |
| 3 | -5.0937 | 6.8739E-03 | 8.4206E-03 | -1.352E-02 | 6.5673E-03 | -1.4656E-03 | 1.2745E-04 | 0 |
| 4 | -1.4138 | 3.5805E-02 | -1.1393E-02 | 7.1525E-04 | 5.2601E-04 | 2.0522E-04 | -1.7602E-04 | 2.6667E-05 |
| 5 | -7.3577 | -7.4171E-03 | -1.1385E-02 | 1.7288E-02 | -1.0014E-02 | 3.789E-03 | -8.8112E-04 | 8.7887E-05 |
| 6 | -5.828 | -3.6601E-02 | 3.8313E-03 | 6.6344E-03 | -1.7254E-03 | 8.7748E-05 | 5.2552E-06 | 0 |
| 7 | 0.10852 | -8.8133E-02 | 9.5457E-02 | -6.4486E-02 | 2.4605E-02 | -4.6156E-03 | 3.152E-04 | 0 |
| 9 | 1.6207 | -4.2794E-02 | 8.3301E-02 | -6.4126E-02 | 2.4127E-02 | -4.566E-03 | 3.3476E-04 | 0 |
| 10 | 2.9713 | -5.2242E-03 | 2.208E-02 | -1.2583E-02 | 3.9802E-03 | -8.1223E-04 | 1.1872E-04 | 0 |
| 11 | 20.338 | -7.8742E-02 | 3.2145E-02 | -9.6992E-03 | 1.4132E-03 | 4.9716E-05 | 0 | 0 |
| 12 | 8.7578 | -6.9565E-02 | 2.4847E-02 | -8.6343E-03 | 1.8061E-03 | -1.744E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.0481 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.51 | mm | 0.244 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.75 | mm | 0.086 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.03 | mm | 0.12 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
