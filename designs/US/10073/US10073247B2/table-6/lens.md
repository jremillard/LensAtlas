# Infrared lens, 5 elements, 2.28 mm, f/1.55

- lens: US10073247B2/table-6
- source: US10073247B2
- example: Table 6, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.28
- f_number: 1.55
- half_field_deg: 53
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 4 aspheric surfaces.
The focal length is 2.28 mm at f/1.55, with a half field of 53 degrees.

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
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.473 | 1 | 1.508 / 64.1 | element 1 |
| 2 | 2.483 | 1.191 | air |  |
| 3 | 4.354 | 0.925 | 1.616 / 23.5 | element 2, asphere |
| 4 | 3.169 | 0.62 | air | asphere |
| 5 | -17.827 | 1.812 | 1.616 / 23.5 | element 3, asphere |
| 6 | -2.174 | -0.528 | air | asphere |
| 7 | infinity | 0.628 | air | stop |
| 8 | 10.229 | 2.716 | 1.816 / 23.8 | element 4 |
| 9 | -3.438 | 0.055 | air |  |
| 10 | -3.274 | 1.078 | 1.559 / 56.4 | element 5 |
| 11 | -76.241 | 1 | air |  |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 1.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.61928 | -9.6099E-03 | -2.2161E-03 | 6.3765E-04 | -1.1988E-04 | -1.1401E-14 |
| 4 | 4.5448 | -1.5886E-02 | -4.5856E-03 | 1.0682E-03 | -7.2912E-04 | 0 |
| 5 | -1 | -2.3955E-02 | -1.9071E-03 | -2.5136E-03 | 1.5687E-04 | -1.1465E-14 |
| 6 | 0.12057 | 6.598E-04 | -9.3239E-04 | 4.3725E-04 | -1.6067E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.91 | mm | 0.215 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.15 | mm | 0.0492 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
