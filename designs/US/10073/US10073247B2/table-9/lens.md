# Infrared lens, 5 elements, 1.94 mm, f/1.25

- lens: US10073247B2/table-9
- source: US10073247B2
- example: Table 9, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 1.25
- half_field_deg: 60.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 2 aspheric surfaces.
The focal length is 1.94 mm at f/1.25, with a half field of 60.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.493 | 1 | 1.816 / 23.8 | element 1 |
| 2 | 3.119 | 3.31 | air |  |
| 3 | 5.34 | 1.25 | 1.816 / 23.8 | element 2 |
| 4 | 11.016 | 0.95 | air |  |
| 5 | -3.898 | 1.64 | 1.616 / 23.5 | element 3, asphere |
| 6 | -3.114 | -0.05 | air | asphere |
| 7 | infinity | 0.15 | air | stop |
| 8 | 7.602 | 2.62 | 1.816 / 23.8 | element 4 |
| 9 | -4.071 | 0.086 | air |  |
| 10 | -3.749 | 0.8 | 1.508 / 64.1 | element 5 |
| 11 | -9.936 | 1 | air |  |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 1.844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.819 | -9.8123E-03 | 1.3534E-03 | -4.3576E-04 | 1.2503E-04 |
| 6 | 0.18855 | -5.932E-04 | 1.5036E-03 | -4.0257E-04 | 6.6936E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.56 | mm | 0.0925 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.98 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.39 | mm | 0.0991 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
