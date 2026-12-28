# Telephoto lens, 3 elements, 28.22 mm, f/3.53

- lens: US11480757B2/embodiment-7
- source: US11480757B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.22
- f_number: 3.53
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
28.22 mm at f/3.53, with a half field of 5.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.994 | 1.616 | 1.566 / 37.4 | element 1, asphere |
| 2 | 20.007 | 0.055 | air | asphere |
| 3 | 8.656 | 0.814 | 1.614 / 26 | element 2, asphere |
| 4 | 3.743 | 1.329 | air | asphere |
| 5 | 24.681 | 0.989 | 1.804 / 46.6 | element 3 |
| 6 | -55.436 | -0.02 | air |  |
| 7 | infinity | 5.02 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0214 | 1.1253E-05 | -1.5239E-04 | 2.684E-05 | -2.5652E-06 | 1.4036E-07 | -4.1297E-09 | 4.594E-11 |
| 2 | 0 | -3.1455E-03 | 8.8774E-04 | -1.8551E-04 | 2.2826E-05 | -1.5924E-06 | 5.8485E-08 | -8.8379E-10 |
| 3 | 0 | -5.3999E-03 | 1.5974E-03 | -3.5418E-04 | 4.4949E-05 | -3.2303E-06 | 1.2322E-07 | -1.94E-09 |
| 4 | -0.5219 | -3.7578E-03 | 7.8779E-04 | -2.3161E-04 | 3.649E-05 | -3.262E-06 | 1.5691E-07 | -3.1597E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.22 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.51 | mm | 0.116 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.47 | mm | 0.0918 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.36 | mm | 0.171 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
