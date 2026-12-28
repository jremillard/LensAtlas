# Miniature camera lens, 5 elements, 4.027 mm, f/2.25

- lens: US8953256B2/embodiment-7
- source: US8953256B2
- example: Embodiment 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.027
- f_number: 2.25
- half_field_deg: 35.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.027 mm at f/2.25, with a half field of 35.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.754 | 0.62 | 1.5094 / 55.87 | element 1, asphere |
| 2 | -4.905 | 0.098 | air | stop, asphere |
| 3 | -2.135 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -317.746 | 0.098 | air | asphere |
| 5 | 1.348 | 0.28 | 1.6355 / 23.91 | element 3, asphere |
| 6 | 1.552 | 0.672 | air | asphere |
| 7 | -2.71 | 0.734 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.983 | 0.072 | air | asphere |
| 9 | -14.519 | 0.662 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.357 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.009 | -5.811E-02 | 2.325E-02 | -1.5E-01 | 1.695E-01 | -1.609E-01 | 4.598E-02 | 2.857E-03 |
| 2 | 0 | 2.422E-02 | -7.971E-02 | 5.86E-02 | -6.507E-02 | 2.683E-02 | 3.317E-02 | -2.947E-02 |
| 3 | 0 | 2.991E-01 | -3.516E-01 | 3.136E-01 | 7.415E-02 | -4.539E-01 | 4.771E-01 | -1.827E-01 |
| 4 | 0 | 1.361E-03 | 1.146E-02 | 1.814E-02 | -1.785E-02 | 7.247E-02 | -4.96E-02 | -9.621E-03 |
| 5 | 0 | -3.053E-01 | 1.154E-01 | -3.447E-01 | 4.95E-01 | -2.564E-01 | 2.948E-02 | -3.599E-03 |
| 6 | 0 | -1.388E-02 | -2.703E-01 | 2.229E-01 | 2.37E-02 | -9.698E-02 | 3.836E-02 | -4.698E-03 |
| 7 | 0 | 2.672E-02 | 7.487E-03 | -3.182E-02 | 1.367E-01 | -1.825E-01 | 1.07E-01 | -2.583E-02 |
| 8 | -0.6262 | 2.652E-01 | -1.904E-01 | 1.494E-01 | -3.415E-02 | 5.199E-04 | -2.268E-03 | 9.359E-04 |
| 9 | 0 | -5.757E-02 | 9.569E-03 | 1.921E-02 | -1.111E-02 | 2.512E-03 | -2.319E-04 | 2.393E-06 |
| 10 | -8.393 | -8.762E-02 | 4.787E-02 | -2.236E-02 | 7.198E-03 | -1.491E-03 | 1.763E-04 | -9.003E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.027 | mm | 0.0161 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.618 | mm | 0.0209 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.384 | mm | 0.0271 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.05 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
