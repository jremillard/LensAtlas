# Miniature camera lens, 4 elements, 4.49 mm, f/2.8

- lens: US8358475B2/embodiment-2
- source: US8358475B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.49
- f_number: 2.8
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.49 mm at f/2.8, with a
half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.195 | air | stop |
| 2 | 1.49111 | 0.538 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.9139 | 0.07 | air | asphere |
| 4 | 1.90475 | 0.253 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.25988 | 0.91 | air | asphere |
| 6 | -0.81331 | 0.393 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.87131 | 0.05 | air | asphere |
| 8 | 1.52786 | 0.458 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.45016 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.773684 | 7.2609E-04 | 4.33702E-02 | 3.82962E-02 | -2.71197E-01 | 1.9339E-01 | 1.39943E-01 | -3.32217E-01 |
| 3 | -1 | -6.40004E-01 | 1.39135E-01 | 5.3936E-01 | -3.94918E-01 | -1.98789E-01 | -9.49336E-02 | 1.9685E-01 |
| 4 | -1 | -7.58472E-01 | 1.2561E-01 | 1.10914E+00 | -6.61511E-01 | -1.80119E-01 | -5.28239E-01 | 5.99525E-01 |
| 5 | -9.8776 | -1.71701E-01 | 1.66189E-01 | 5.62443E-01 | -7.27641E-01 | 4.08541E-01 | 1.53861E-02 | -2.09721E-01 |
| 6 | -4.71989 | -6.37771E-01 | 5.43891E-01 | -6.48104E-01 | 4.78222E-01 | 1.30774E-01 | 1.72731E-01 | -3.37538E-01 |
| 7 | -0.69111 | -1.92678E-02 | 4.65501E-02 | -1.4089E-01 | 1.67754E-01 | 2.493E-02 | -2.48886E-02 | -1.12975E-02 |
| 8 | -14.1527 | -6.74142E-02 | 4.04117E-02 | -1.23921E-02 | 1.03005E-03 | 2.64036E-04 | -3.16242E-05 | -2.95884E-06 |
| 9 | -10.7813 | -8.49049E-02 | 3.30183E-02 | -7.79866E-03 | 5.66904E-04 | 4.24885E-05 | 9.16497E-06 | -2.65366E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.56 | mm | 0.0685 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.98 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.11 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 51.65 | mm | 0.413 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
