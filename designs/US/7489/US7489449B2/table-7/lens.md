# Zoom lens, 11 elements, 16.75 to 26.71 mm, f/2.05 to 2.7

- lens: US7489449B2/table-7
- source: US7489449B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.75 to 26.71
- f_number: 2.05 to 2.7
- half_field_deg: 33.6 to 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.75 to 26.71 mm at f/2.05
to 2.7, with a half field of 33.6 to 22.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.75 | 2.05 | 33.6 | 19.7 | 21.82 | 1.49 | 33.5 | 0.526565 |
| 2 | 21.16 | 2.34 | 27.6 | 9.43 | 22.84 | 2.72 | 39.1 | 0.431834 |
| 3 | 26.71 | 2.7 | 22.4 | 2.42 | 21.16 | 4.57 | 45.03 | 0.284534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.624 | 5.11 | 1.72916 / 54.7 | element 1 |
| 2 | 177.513 | 0.5 | air |  |
| 3 | 39.339 | 1.62 | 1.83481 / 42.7 | element 2 |
| 4 | 20.648 | 5.59 | air |  |
| 5 | 106.016 | 1.4 | 1.834 / 37.2 | element 3 |
| 6 | 23.66 | 3.99 | air |  |
| 7 | 218.629 | 3.88 | 1.84666 / 23.8 | element 4 |
| 8 | -51.399 | 0.2 | air |  |
| 9 | -49.871 | 1.3 | 1.60311 / 60.7 | element 5 |
| 10 | 39.21 | d10 | air |  |
| 11 | 40.892 | 3.79 | 1.58144 / 40.7 | element 6 |
| 12 | -210.669 | d12 | air |  |
| 13 | 24.06 | 4.48 | 1.60311 / 60.7 | element 7 |
| 14 | -54.955 | d14 | air |  |
| 15 | 99.557 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 16 | 18.531 | 3.3 | air | asphere |
| 17 | -23.519 | 1.2 | 1.80518 / 25.4 | element 9 |
| 18 | -455.56 | 0.15 | air |  |
| 19 | -634.448 | 3.64 | 1.5725 / 57.8 | element 10 |
| 20 | -29.491 | 0.2 | air |  |
| 21 | 176.562 | 4.96 | 1.6134 / 44.3 | element 11 |
| 22 | -20.847 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 15 | -1 | -1.035344E-04 | -4.4919518E-05 | -3.5496227E-06 | -1.0131108E-07 | 3.9824904E-09 | 7.22071E-10 | 8.0720078E-11 |
| 16 | -1 | -7.4030668E-05 | 3.7547762E-06 | -3.100427E-06 | -3.2015221E-08 | 1.1760558E-08 | 1.352287E-09 | 4.337232E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 15 | 9.3347595E-12 | 8.8358738E-13 | 3.05021E-14 | -8.4958313E-15 | -2.0064778E-15 | -1.8249307E-16 | -2.6186592E-17 |
| 16 | -9.1688212E-12 | -1.9597767E-12 | -1.6791332E-13 | 7.8446395E-15 | 5.306561E-15 | 3.725391E-16 | -1.0032141E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 15 | 5.1359E-18 | 2.0826063E-21 | 2.4986267E-37 | 3.9921875E-38 |
| 16 | 2.7317807E-18 | -8.7157272E-33 | -7.3577881E-38 | -1.0839844E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.75 | mm | 0.067 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 21.16 | mm | 0.0846 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 26.71 | mm | 0.107 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
