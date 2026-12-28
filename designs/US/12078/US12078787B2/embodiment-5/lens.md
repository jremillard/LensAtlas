# Telephoto lens, 6 elements, 19.08 mm, f/2.95

- lens: US12078787B2/embodiment-5
- source: US12078787B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.08
- f_number: 2.95
- half_field_deg: 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 6 elements and 10 aspheric surfaces. The focal length is 19.08 mm at
f/2.95, with a half field of 10.3 degrees.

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
- Half field: 10.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.613 | 6.5 | 1.534 / 56 | element 1 |
| 2 | infinity | 1.4 | air |  |
| 3 | infinity | -0.312 | air | stop |
| 4 | 6.503 | 1.196 | 1.545 / 56.1 | element 2, asphere |
| 5 | 238.44 | 0.311 | air | asphere |
| 6 | 15.46 | 1.047 | 1.544 / 56 | element 3, asphere |
| 7 | -1595.098 | 0.082 | air | asphere |
| 8 | 14.078 | 1.232 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.919 | 1.925 | air | asphere |
| 10 | -3.338 | 1.547 | 1.544 / 56 | element 5, asphere |
| 11 | -3.566 | 0.1 | air | asphere |
| 12 | 16.231 | 0.531 | 1.66 / 20.4 | element 6, asphere |
| 13 | 20.701 | 9.295 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.403 | -1.2551E-04 | 5.5398E-05 | -8.9933E-06 | 9.0455E-07 | -4.1388E-08 | 1.128E-09 |
| 5 | 24.323 | -5.3884E-04 | -7.9339E-05 | 4.9742E-05 | -7.0172E-06 | 4.3128E-07 | -1.0019E-08 |
| 6 | -2.7666 | 9.3962E-04 | -7.0732E-04 | 2.0438E-04 | -2.4948E-05 | 1.3154E-06 | -2.6019E-08 |
| 7 | 99 | 6.4693E-04 | -2.3541E-04 | 6.0923E-05 | -9.1026E-06 | 5.737E-07 | -1.3233E-08 |
| 8 | -46.153 | -2.5917E-03 | 1.0531E-03 | -3.3516E-04 | 5.1761E-05 | -3.7267E-06 | 1.0334E-07 |
| 9 | -0.66963 | -4.9599E-03 | 1.5931E-03 | -5.9486E-04 | 1.1528E-04 | -1.0144E-05 | 3.3322E-07 |
| 10 | -0.033982 | 7.2763E-03 | 1.7652E-04 | -2.8134E-04 | 8.3364E-05 | -9.3557E-06 | 3.9083E-07 |
| 11 | -2.4681 | 2.2431E-03 | -5.4235E-04 | 2.7979E-05 | 1.2955E-05 | -2.0166E-06 | 8.409E-08 |
| 12 | 19.424 | -7.4115E-03 | 8.941E-04 | -9.5519E-05 | 1.2273E-05 | -1.1376E-06 | 3.8454E-08 |
| 13 | -13.999 | -1.0704E-02 | 1.9258E-03 | -2.8674E-04 | 3.2918E-05 | -2.2422E-06 | 6.2915E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.08 | mm | 0.0763 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 119.06 | mm | 0.952 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.25 | mm | 0.098 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.15 | mm | 0.225 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.93 | mm | 0.0714 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 68.88 | mm | 0.551 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 108.76 | mm | 0.87 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
