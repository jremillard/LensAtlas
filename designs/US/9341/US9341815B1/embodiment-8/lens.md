# Infrared lens, 3 elements, 1.97 mm, f/2.25

- lens: US9341815B1/embodiment-8
- source: US9341815B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.25
- half_field_deg: 33
- wavelength_um: 0.81
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.97 mm at f/2.25, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.81 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.851 | 0.486 | 1.507 / 56.8 | element 1, asphere |
| 2 | -97.921 | 0.029 | air | asphere |
| 3 | infinity | 0.385 | air | stop |
| 4 | -0.767 | 0.375 | 1.57 / 30.2 | element 2, asphere |
| 5 | -0.484 | 0.149 | air | asphere |
| 6 | 5.604 | 0.2 | 1.615 / 23.4 | element 3, asphere |
| 7 | 0.553 | 0.27 | air | asphere |
| 8 | infinity | 0.3 | 1.57 / 30.2 |  |
| 9 | infinity | 0.109 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.070344 | -1.7581E-01 | 6.0806E-01 | -5.1866E+00 | 9.7123E+00 | 4.3444E+00 | -8.1166E+01 | 1.0266E+02 |
| 2 | -90 | -2.2401E-01 | -4.3152E-01 | -3.0812E+00 | 1.0331E+01 | 0 | 0 | 0 |
| 4 | -6.6076 | -1.9018E+00 | -1.8886E+01 | 3.1337E+02 | -2.5527E+03 | 1.3826E+04 | -4.2587E+04 | 5.3537E+04 |
| 5 | -3.4153 | -2.5529E+00 | 1.1223E+01 | -5.4473E+01 | 2.2084E+02 | -3.1587E+02 | 1.8698E+01 | 1.2883E+02 |
| 6 | -17.713 | -5.4677E+00 | 3.2609E+01 | -1.3676E+02 | 3.9497E+02 | -7.2324E+02 | 7.3446E+02 | -3.0926E+02 |
| 7 | -12.526 | -1.6984E+00 | 4.655E+00 | -7.527E+00 | 3.1265E+00 | 7.887E+00 | -1.191E+01 | 4.9157E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.01 | mm | 0.00808 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
