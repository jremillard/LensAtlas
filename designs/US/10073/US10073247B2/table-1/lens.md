# Infrared lens, 5 elements, 1.77 mm, f/1.15

- lens: US10073247B2/table-1
- source: US10073247B2
- example: Table 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.15
- half_field_deg: 67
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 4 aspheric surfaces.
The focal length is 1.77 mm at f/1.15, with a half field of 67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.107 | 1.25 | 1.963 / 20.7 | element 1, asphere |
| 2 | 2.586 | 3.355 | air | asphere |
| 3 | 10.257 | 1.106 | 1.967 / 21 | element 2 |
| 4 | 59.907 | 0.677 | air |  |
| 5 | -12.317 | 1.968 | 1.635 / 20.4 | element 3, asphere |
| 6 | -3.429 | -0.334 | air | asphere |
| 7 | infinity | 0.434 | air | stop |
| 8 | 15.761 | 1.596 | 1.967 / 21 | element 4 |
| 9 | -7.008 | 1.537 | 1.509 / 64.2 | element 5 |
| 10 | -13.75 | 1 | air |  |
| 11 | infinity | 0.4 | 1.509 / 64.2 |  |
| 12 | infinity | 1.807 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.4471 | -1.865E-05 | -1.2861E-05 | -1.3085E-08 | 1.3872E-08 |
| 2 | 0.05005 | 1.3186E-03 | -2.5137E-04 | 1.0084E-04 | -1.4007E-05 |
| 5 | 30.167 | -9.3073E-03 | -1.971E-04 | -1.1894E-04 | -7.4947E-07 |
| 6 | -0.38383 | -1.8649E-03 | -3.2601E-04 | 2.0147E-05 | -5.9894E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.65 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.89 | mm | 0.0551 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.42 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
