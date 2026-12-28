# Camera lens, 8 elements, 10.78 mm, f/1.4

- lens: US10330892B2/example-6
- source: US10330892B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.78
- f_number: 1.4
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and 16
aspheric surfaces. The focal length is 10.78 mm at f/1.4, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.012 | 1.441 | 1.5443 / 55.86 | element 1, asphere |
| 2 | 500 | 0.182 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 31.059 | 0.947 | 1.5348 / 55.66 | element 2, asphere |
| 5 | 104.847 | 0.033 | air | asphere |
| 6 | 6.665 | 0.621 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 4.265 | 0.879 | air | asphere |
| 8 | 14.405 | 1.516 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -158.049 | 0.03 | air | asphere |
| 10 | 8.339 | 0.784 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 7.732 | 1.821 | air | asphere |
| 12 | -113.609 | 1.485 | 1.5443 / 55.86 | element 6, asphere |
| 13 | -6.401 | 0.03 | air | asphere |
| 14 | 33.865 | 2.055 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 10.413 | 0.98 | air | asphere |
| 16 | 9.443 | 1.067 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 4.104 | 0.6 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.086E-04 | -5.894E-05 | 3.949E-06 | -1.95E-07 | 1.125E-09 | 0 | 0 |
| 2 | 0 | -1.119E-04 | 5.614E-05 | -3.523E-06 | 5.667E-09 | 0 | 0 | 0 |
| 4 | 0 | 1.145E-03 | -2.107E-05 | 2.641E-06 | -2.871E-07 | 6.407E-09 | 0 | 0 |
| 5 | 0 | 1.926E-04 | -9.174E-06 | -4.94E-06 | 1.138E-07 | 2.517E-09 | 0 | 0 |
| 6 | 0 | -8.542E-03 | 8.311E-04 | -5.645E-05 | 1.774E-06 | -1.678E-08 | 0 | 0 |
| 7 | 0 | -1.064E-02 | 8.898E-04 | -7.118E-05 | 3.103E-06 | -7.492E-08 | 0 | 0 |
| 8 | 0 | 6.364E-04 | -2.378E-04 | 1.354E-05 | -4.16E-07 | 0 | 0 | 0 |
| 9 | 0 | -1.035E-03 | -1.291E-04 | -8.13E-07 | 2.915E-07 | -4.761E-09 | 0 | 0 |
| 10 | 0 | -5.713E-03 | -2.956E-05 | -2.817E-06 | 3.099E-07 | 0 | 0 | 0 |
| 11 | 0 | -4.106E-03 | -5.567E-05 | 1.167E-06 | 0 | 0 | 0 | 0 |
| 12 | 0 | -5.672E-04 | 1.634E-04 | -2.484E-05 | 6.637E-07 | 0 | 0 | 0 |
| 13 | -2.119 | 6.26E-08 | 8.574E-05 | -1.597E-05 | 5.766E-07 | 0 | 0 | 0 |
| 14 | 0 | -9.062E-04 | -2.403E-05 | -2.33E-05 | 2.815E-06 | -1.283E-07 | 2.058E-09 | 0 |
| 15 | 0 | -4.136E-04 | -2.974E-04 | 2.361E-05 | -1.026E-06 | 2.74E-08 | -4.235E-10 | 2.881E-12 |
| 16 | 0 | -8.951E-03 | 1.626E-04 | 1.011E-05 | -4.948E-07 | 8.047E-09 | -4.607E-11 | 0 |
| 17 | -4.03 | -5.2E-03 | 2.214E-04 | -6.456E-06 | 1.285E-07 | -1.403E-09 | 5.793E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.78 | mm | 0.0431 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.76 | mm | 0.198 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -361.26 | mm | 2.89 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.4 | mm | 0.0992 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -25.33 | mm | 0.203 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -14.59 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.3 deg | 7 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
