# Wide-angle lens, 7 elements, 3.257 mm, f/1.4

- lens: US9857565B2/embodiment-4
- source: US9857565B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.257
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 3.257 mm at f/1.4,
with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.28707842 | 1.969 | 1.517 / 64.2 | element 1 |
| 2 | 10.41156546 | 6.619 | air |  |
| 3 | -65.82335914 | 1.974 | 1.564 / 60.67 | element 2 |
| 4 | 7.136976416 | 3.231 | air |  |
| 5 | 109.5394495 | 19.548 | 2.001 / 29.13 | element 3 |
| 6 | -14.7634052 | 0.617 | air |  |
| 7 | infinity | -0.567 | air | stop |
| 8 | 6.668913005 | 6.099 | 1.497 / 81.61 | element 4 |
| 9 | -7.080243238 | 0.054 | air |  |
| 10 | -7.05809847 | 0.745 | 2.003 / 19.32 | element 5 |
| 11 | 13.8862266 | 1.031 | air |  |
| 12 | 11.40339084 | 3.137 | 2.001 / 29.13 | element 6 |
| 13 | -14.24978733 | 1.359 | air |  |
| 14 | 18.3304549 | 2.665 | 1.65 / 21.4 | element 7, asphere |
| 15 | 14.33265272 | 1.2 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 2.346981 | -2.241803E-03 | -4.842667E-05 | -3.019976E-06 | 6.197369E-08 |
| 15 | -2.086054 | -3.780031E-04 | -9.343606E-05 | 1.443111E-06 | -6.493857E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2568 | mm | 0.013 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.713 | mm | 0.222 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.275 | mm | 0.0902 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.023561 | mm | 0.112 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.087 | mm | 0.0647 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.543 | mm | 0.0363 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.7 | mm | 0.0536 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -136.2147 | mm | 1.09 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.58392): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
