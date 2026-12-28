# Infrared lens, 5 elements, 1.95 mm, f/1.55

- lens: US10073247B2/table-3
- source: US10073247B2
- example: Table 3, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 1.55
- half_field_deg: 60
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 4 aspheric surfaces.
The focal length is 1.95 mm at f/1.55, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.63 / 33.8 | element 1 |
| 2 | 2.806 | 3.817 | air |  |
| 3 | 4.914 | 0.8 | 1.634 / 20.4 | element 2, asphere |
| 4 | 2.926 | 0.53 | air | asphere |
| 5 | 16.916 | 1.811 | 1.566 / 30.2 | element 3, asphere |
| 6 | -2.611 | -0.405 | air | asphere |
| 7 | infinity | 0.505 | air | stop |
| 8 | 7.578 | 3.629 | 1.816 / 23.8 | element 4 |
| 9 | -3.973 | 0.1 | air |  |
| 10 | -3.438 | 0.952 | 1.63 / 60.1 | element 5 |
| 11 | infinity | 1 | air |  |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 0.858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.41024 | -9.9537E-03 | -3.5876E-03 | 7.15E-04 | -2.6165E-04 | 0 |
| 4 | 1.159 | -3.997E-03 | -2.7422E-03 | 7.4815E-04 | 4.5602E-05 | 6.422E-18 |
| 5 | -82.61 | 1.0279E-03 | 2.2269E-04 | -2.6687E-04 | 2.1483E-04 | 0 |
| 6 | 0.18811 | 7.2772E-04 | -5.9604E-04 | 1.9363E-04 | -5.5602E-05 | 6.411E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.52 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
