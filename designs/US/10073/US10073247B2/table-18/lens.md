# Infrared lens, 5 elements, 1.65 mm, f/1.35

- lens: US10073247B2/table-18
- source: US10073247B2
- example: Table 18, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- f_number: 1.35
- half_field_deg: 75
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 4 aspheric surfaces.
The focal length is 1.65 mm at f/1.35, with a half field of 75 degrees.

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
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.017 | 1 | 1.816 / 23.8 | element 1 |
| 2 | 3.1 | 4.184 | air |  |
| 3 | -27.442 | 0.814 | 1.616 / 23.5 | element 2, asphere |
| 4 | 13.576 | 1.471 | air | asphere |
| 5 | 48.021 | 2.08 | 1.654 / 32.2 | element 3 |
| 6 | -3.706 | -0.502 | air |  |
| 7 | infinity | 0.602 | air | stop |
| 8 | 3.763 | 2.347 | 1.508 / 64.2 | element 4 |
| 9 | -4.727 | 0.098 | air |  |
| 10 | -3.892 | 0.8 | 1.616 / 23.5 | element 5, asphere |
| 11 | -15.908 | 1.25 | air | asphere |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 1.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -7.0724E-03 | -7.0495E-04 | 2.182E-04 | -4.7408E-05 | 3.0143E-19 | 4.6353E-21 | 6.9391E-23 |
| 4 | 8.7013 | 2.7246E-03 | 2.6736E-04 | 2.5971E-04 | 1.1719E-06 | 3.0237E-19 | 4.632E-21 | 6.9361E-23 |
| 10 | 0.44901 | 1.588E-03 | -3.1079E-04 | 3.3283E-04 | -3.4083E-05 | 7.9167E-10 | 4.6342E-21 | 6.9362E-23 |
| 11 | -1 | 2.3059E-03 | 1.5767E-04 | 1.539E-04 | -6.628E-06 | 6.3261E-09 | 4.6313E-21 | 6.9361E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.63 | mm | 0.117 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.54 | mm | 0.0363 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
