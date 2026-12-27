# Camera lens, 13 elements, 7.91 mm, f/2.8

- lens: US7068440B1/example-3
- source: US7068440B1
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.91
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 13 elements with spherical surfaces only. The focal length is 7.91 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.024 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 30.011 | 4.209 | air |  |
| 3 | infinity | 18.591 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 53.655 | 2.734 | 1.497 / 81.61 | element 2 |
| 6 | -60.633 | 0.1 | air |  |
| 7 | 29.688 | 2.476 | 1.48749 / 70.44 | element 3 |
| 8 | -1164.972 | 1 | air |  |
| 9 | -906.027 | 0.8 | 1.8061 / 40.72 | element 4 |
| 10 | 10.805 | 3.591 | air |  |
| 11 | -13.012 | 0.8 | 1.72916 / 54.67 | element 5 |
| 12 | 17.295 | 2.42 | 1.84666 / 23.78 | element 6 |
| 13 | -27.745 | 20.809 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 18.128 | 1.599 | 1.58913 / 61.25 | element 7 |
| 16 | -562.993 | 0.1 | air |  |
| 17 | infinity | 9.78 | air |  |
| 18 | infinity | 0.1 | air |  |
| 19 | -2983.205 | 2.113 | 1.497 / 81.61 | element 8 |
| 20 | -10.941 | 0.8 | 1.834 / 37.34 | element 9 |
| 21 | -47.672 | 18.057 | air |  |
| 22 | 22.371 | 4.684 | 1.48749 / 70.44 | element 10 |
| 23 | -34.162 | 0.1 | air |  |
| 24 | 16.846 | 5.242 | 1.5168 / 64.2 | element 11 |
| 25 | -23.369 | 13.588 | 1.8061 / 40.72 | element 12 |
| 26 | 15.694 | 1 | air |  |
| 27 | 9.383 | 2.649 | 1.53048 / 55.72 | element 13 |
| 28 | 12.912 | 1.808 | air |  |
| 29 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 32 | infinity | 1.002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.91 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
