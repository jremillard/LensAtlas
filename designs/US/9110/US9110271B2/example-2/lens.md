# Miniature camera lens, 7 elements, 6.76 mm, f/2.4

- lens: US9110271B2/example-2
- source: US9110271B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.76
- f_number: 2.4
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.76 mm at f/2.4, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 4.594 | 0.823 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -16.373 | 0.04 | air | asphere |
| 4 | 5.408 | 0.5 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 3.185 | 0.681 | air | asphere |
| 6 | -96.794 | 1.07 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -5 | 0.05 | air | asphere |
| 8 | -13.759 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 25.844 | 0.402 | air | asphere |
| 10 | -3.482 | 1.17 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.955 | 0.053 | air | asphere |
| 12 | 9.153 | 0.79 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 5.035 | 0.558 | air | asphere |
| 14 | 5.922 | 1.055 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 2.448 | 0.7 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.727E-04 | -9.186E-04 | 1.113E-04 | -1.114E-04 | 0 | 0 | 0 |
| 3 | 0 | 5.079E-03 | -9.582E-04 | -1.166E-03 | 1.777E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.136E-02 | 4.624E-03 | -2.286E-03 | 3.469E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.352E-02 | 5.871E-03 | -1.751E-03 | 1.681E-04 | 0 | 0 | 0 |
| 6 | 0 | -5.571E-03 | -1.228E-03 | -1.266E-04 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.838E-03 | -2.322E-03 | -1.902E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.684E-02 | 1.436E-04 | -3.751E-04 | 5.333E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.445E-02 | 9.193E-04 | -1.649E-04 | 2.366E-05 | 0 | 0 | 0 |
| 10 | 0 | 2.918E-03 | 2.119E-03 | -2.564E-05 | -7.078E-06 | 0 | 0 | 0 |
| 11 | -2.608 | -1.281E-02 | 2.149E-03 | 1.211E-04 | -1.42E-05 | -9.25E-07 | 6.974E-08 | 0 |
| 12 | 0 | -5.078E-04 | -5.507E-04 | 1.93E-05 | -2.678E-06 | 1.477E-07 | 0 | 0 |
| 13 | 0 | -5.777E-03 | -1.324E-04 | 4.101E-06 | -1.94E-07 | 2.571E-08 | -7.787E-10 | 0 |
| 14 | 0 | -1.507E-02 | 5.716E-04 | 7.109E-06 | -9.253E-07 | 1.295E-08 | 2.428E-10 | -5.5E-12 |
| 15 | -5.026 | -8.309E-03 | 4.648E-04 | -1.959E-05 | 5.065E-07 | -7.576E-09 | 6.471E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.76 | mm | 0.027 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
