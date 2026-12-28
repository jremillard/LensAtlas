# Miniature camera lens, 3 elements, 1.22 mm, f/2.6

- lens: US8724239B2/embodiment-4
- source: US8724239B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.22
- f_number: 2.6
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 1.22 mm at f/2.6, with a
half field of 41.9 degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.5267 | 0.29 | 1.64 / 23.3 | element 1, asphere |
| 2 | -19.9791 | 0.513 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 5.9229 | 0.794 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.43755 | 0.05 | air | asphere |
| 6 | 3.1513 | 0.257 | 1.634 / 23.8 | element 3, asphere |
| 7 | 0.66815 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.26749E-01 | -9.34024E-01 | 4.91842E-01 | 8.7407E-01 | -1.04198E+00 | 5.74275E-01 | 0 |
| 2 | 0 | 1.40328E+00 | -1.87115E-01 | -5.04593E+00 | 1.47873E+01 | 6.94582E+00 | 0 | 0 |
| 4 | -5.83718 | -7.76348E-01 | 4.43581E+00 | -1.2922E+02 | 7.03639E+02 | -2.03115E+00 | 0 | 0 |
| 5 | -0.930437 | 3.16707E-01 | -1.05859E+00 | -6.12188E+00 | 1.61533E+01 | -1.66525E+01 | -1.89927E+00 | 0 |
| 6 | -244.11 | -1.6288E+00 | 2.88215E+00 | -1.44315E+01 | 4.14054E+01 | -7.18595E+01 | 8.1784E+00 | 1.62863E+02 |
| 7 | -1.94223 | -2.93034E+00 | 1.10111E+01 | -3.2009E+01 | 5.54145E+01 | -4.57952E+01 | 1.61049E+00 | 1.52527E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.04 | mm | 0.0963 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
