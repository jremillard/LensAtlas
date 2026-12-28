# Wide-angle lens, 5 elements, 1.279 mm, f/2.35

- lens: US12366728B2/embodiment-5
- source: US12366728B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.279
- f_number: 2.35
- half_field_deg: 60.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
acquisition module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.279 mm at f/2.35, with a half field of 60.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.585 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.264 | 0.23 | 1.535 / 55.79 | element 1, asphere |
| 2 | 0.897 | 0.523 | air | asphere |
| 3 | 1.044 | 0.632 | 1.66 / 20.1 | element 2, asphere |
| 4 | 1.653 | 0.248 | air | asphere |
| 5 | infinity | 0.106 | air | stop in the patent, stop |
| 6 | 3.451 | 0.76 | 1.535 / 55.79 | 5 in the patent, element 3, asphere |
| 7 | -1.198 | 0.05 | air | 6 in the patent, asphere |
| 8 | 10.819 | 0.311 | 1.66 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 5.215 | 0.404 | air | 8 in the patent, asphere |
| 10 | 1.098 | 0.629 | 1.535 / 55.79 | 9 in the patent, element 5, asphere |
| 11 | 1.742 | 0.308 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.167 | 11 in the patent |
| 13 | infinity | 0.362 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 98.88 | 7.835E-02 | -6.319E-02 | 4.828E-02 | -2.705E-02 | 1.063E-02 | -2.84E-03 | 4.896E-04 |
| 2 | -1.723 | 4.757E-02 | -9.301E-02 | 1.407E-01 | -2.928E-01 | 5.141E-01 | -5.014E-01 | 2.639E-01 |
| 3 | -0.3549 | -1.151E-01 | 9.276E-02 | -4.479E-01 | 1.695E+00 | -2.505E+00 | 1.857E+00 | -5.758E-01 |
| 4 | 2.183 | 2.572E-01 | -6.786E-01 | 1.58E+01 | -1.05E+02 | 4.379E+02 | -9.969E+02 | 1.011E+03 |
| 6 | 8.781 | -4.442E-02 | -2.59E-01 | 2.453E-01 | 1.488E-01 | -1.136E+00 | 1.226E+00 | 0 |
| 7 | 0.6413 | -4.689E-01 | -2.939E-01 | 2.974E+00 | -7.331E+00 | 8.254E+00 | -2.898E+00 | -8.463E-01 |
| 8 | 99 | -3.661E-01 | -5.885E-01 | 1.766E+00 | -1.696E+00 | -3.195E+00 | 8.292E+00 | -4.734E+00 |
| 9 | -99 | -6.708E-02 | -2.094E-01 | 5.37E-01 | -7.231E-01 | 5.523E-01 | -1.673E-01 | 0 |
| 10 | -4.615 | -2.834E-02 | -9.813E-02 | 1.648E-01 | -1.599E-01 | 1.148E-01 | -6.13E-02 | 2.13E-02 |
| 11 | -3.521 | -4.979E-02 | -9.394E-02 | 1.264E-01 | -8.681E-02 | 4.291E-02 | -1.584E-02 | 3.855E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.895E-05 | 2.147E-06 |
| 2 | -7.215E-02 | 8.145E-03 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -4.088E-03 | 3.237E-04 |
| 11 | -5.222E-04 | 2.915E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.279 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.617 | mm | 0.0129 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.039 | mm | 0.0243 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.763 | mm | 0.0141 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.6 | mm | 0.125 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.145 | mm | 0.0332 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
