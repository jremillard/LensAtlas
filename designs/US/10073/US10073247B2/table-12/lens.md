# Infrared lens, 6 elements, 1.94 mm, f/1.25

- lens: US10073247B2/table-12
- source: US10073247B2
- example: Table 12, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 1.25
- half_field_deg: 60.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 2 aspheric surfaces.
The focal length is 1.94 mm at f/1.25, with a half field of 60.6 degrees.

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
- Half field: 60.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.106 | 1 | 1.816 / 23.8 | element 1 |
| 2 | 3.119 | 3.34 | air |  |
| 3 | 3.484 | 0.65 | 1.616 / 23.5 | element 2, asphere |
| 4 | 2.904 | 1.19 | air | asphere |
| 5 | infinity | 2.2 | 1.816 / 23.8 | element 3 |
| 6 | -3.729 | -0.39 | air |  |
| 7 | infinity | 0.49 | air | stop |
| 8 | 6.784 | 3.24 | 1.737 / 26.5 | element 4 |
| 9 | -3.288 | 0.01 | 1.501 / 38.8 | element 5 |
| 10 | -3.286 | 0.6 | 1.816 / 23.8 | element 6 |
| 11 | -23.297 | 1 | air |  |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 1.265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.14115 | -3.684E-03 | -6.9874E-03 | 7.6294E-04 | -1.4676E-04 |
| 4 | 0.38986 | 4.5706E-03 | -7.6085E-03 | 3.1703E-04 | 3.4198E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -49.44 | mm | 0.396 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
