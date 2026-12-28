# Wide-angle lens, 8 elements, 6.233 mm, f/1.64

- lens: US12461341B2/table-1
- source: US12461341B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.233
- f_number: 1.64
- half_field_deg: 50.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.233 mm at f/1.64, with a half field
of 50.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160.989 | 0.703 | 1.59 / 67 | element 1 |
| 2 | 4.433 | 1.625 | air |  |
| 3 | 29.705 | 2.889 | 1.95 / 16.5 | element 2 |
| 4 | 150 | 0.695 | air |  |
| 5 | infinity | 2.219 | air | stop |
| 6 | 19.512 | 2.61 | 1.62 / 64 | element 3, asphere |
| 7 | -8.873 | 0.057 | air | asphere |
| 8 | -7244.374 | 2.332 | 1.5 / 82 | element 4 |
| 9 | -10.391 | 0.057 | air |  |
| 10 | -13.854 | 0.482 | 1.76 / 26 | element 5 |
| 11 | 15 | 1.186 | air |  |
| 12 | 25 | 3.041 | 1.88 / 37 | element 6, asphere |
| 13 | -14.313 | 0.057 | air | asphere |
| 14 | 22.693 | 3.669 | 1.73 / 55 | element 7 |
| 15 | -16.312 | 0.057 | air |  |
| 16 | -42.649 | 2.601 | 1.8 / 26 | element 8 |
| 17 | 12.536 | 5.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.494 | -4.1E-04 | 3.42E-07 | 2.62E-07 | -5.81E-09 |
| 7 | -0.00917 | -1.5E-04 | -3.38E-06 | 3.16E-07 | -3.99E-09 |
| 12 | -10.4 | -5.83E-05 | -1.41E-06 | 1.08E-07 | -1E-09 |
| 13 | -0.809 | 1.05E-04 | -2.05E-06 | 7.22E-08 | -2.48E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.233 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.243 | mm | 0.0579 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 38 | mm | 0.304 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.168 | mm | 0.0813 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.764 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.344 | mm | 0.0748 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.681 | mm | 0.0854 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 13.494 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -11.779 | mm | 0.0942 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.47 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated 38.5388): indices are printed rounded (nd 1.95), too
  coarse; 38.54 vs 38.000.
- **Doubtful value** `bf` (calculated 5.44548): same rounded indices; paraxial focus 5.445 vs 5.470.
