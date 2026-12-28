# Telephoto lens, 4 elements, 15.83 mm, f/2.8

- lens: US12436364B2/embodiment-1
- source: US12436364B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.83
- f_number: 2.8
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 15.83 mm at f/2.8, with a half field of 10 degrees.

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
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.394 | air | stop |
| 2 | 10.4972 | 0.929 | 1.569 / 56 | element 1, asphere |
| 3 | 90.9091 | 0.065 | air | asphere |
| 4 | 3.7285 | 1.048 | 1.544 / 56 | element 2, asphere |
| 5 | 7.5031 | 0.04 | air | asphere |
| 6 | 4.0518 | 0.664 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.1575 | 0.813 | air | asphere |
| 8 | 12.2579 | 0.489 | 1.544 / 56 | element 4, asphere |
| 9 | 24.3371 | 0.59 | air | asphere |
| 10 | infinity | 0.352 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.47634 | 3.115821E-04 | -2.925622E-05 | -2.709218E-06 | 1.2216E-06 | 0 | 0 | 0 |
| 3 | -99 | -1.528952E-03 | 9.290574E-06 | 1.408208E-05 | 4.753148E-07 | 0 | 0 | 0 |
| 4 | -1.53543 | 3.0419E-03 | 5.069867E-04 | 3.550884E-04 | -2.349024E-04 | 5.683658E-05 | -6.824818E-06 | 3.16325E-07 |
| 5 | 0.25474 | 8.510634E-03 | -2.180701E-03 | 8.367125E-03 | -7.532903E-03 | 3.372925E-03 | -9.154304E-04 | 1.578135E-04 |
| 6 | -2.00277 | 2.369503E-03 | -7.752955E-03 | 7.831378E-03 | -5.85079E-03 | 2.619016E-03 | -7.087547E-04 | 1.182648E-04 |
| 7 | 0 | -4.89005E-03 | -1.148639E-02 | -6.437476E-03 | 1.038762E-02 | -6.477121E-03 | 2.441265E-03 | -5.769203E-04 |
| 8 | 0 | 2.769041E-02 | -4.398798E-03 | -9.42442E-03 | 9.555224E-03 | -4.855571E-03 | 1.47943E-03 | -2.750545E-04 |
| 9 | 0 | 1.866393E-02 | -7.385457E-04 | -7.98678E-03 | 7.721632E-03 | -3.846695E-03 | 1.0927E-03 | -1.718324E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | -1.697743E-05 | 1.040824E-06 | -2.765024E-08 |
| 6 | -1.174892E-05 | 6.130382E-07 | -1.169583E-08 |
| 7 | 7.91045E-05 | -4.836227E-06 | 0 |
| 8 | 3.005749E-05 | -1.566906E-06 | 0 |
| 9 | 1.323082E-05 | -3.579221E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.83 | mm | 0.0633 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.78 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.41 | mm | 0.0993 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.68 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 44.76 | mm | 0.358 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
