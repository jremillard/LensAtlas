# Wide-angle lens, 11 elements, 12.37 mm, f/2.88

- lens: US9465202B2/example-4
- source: US9465202B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 2.88
- half_field_deg: 49.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 11 elements and 4 aspheric surfaces. The focal length is 12.37 mm at f/2.88, with a half
field of 49.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.408 | 2.2 | 1.58913 / 61.3 | element 1 |
| 2 | 17.011 | 3.22 | air |  |
| 3 | 26.595 | 2.5 | 1.60311 / 60.7 | element 2 |
| 4 | 12.683 | 7.25 | air |  |
| 5 | 75.86 | 2.65 | 1.58313 / 59.5 | element 3, asphere |
| 6 | 10.509 | 3 | air | asphere |
| 7 | 18.638 | 8.3 | 1.88299 / 40.8 | element 4 |
| 8 | -13.211 | 2.71 | 1.5927 / 35.3 | element 5 |
| 9 | 44.449 | 2.6 | air |  |
| 10 | infinity | 3.71 | air | stop |
| 11 | 67.064 | 1.16 | 1.53172 / 48.9 | element 6 |
| 12 | 10.006 | 3.7 | 1.497 / 81.5 | element 7 |
| 13 | 37.905 | 0.3 | air |  |
| 14 | 19.245 | 7.5 | 1.59522 / 67.7 | element 8 |
| 15 | -16.787 | 0.65 | air |  |
| 16 | -31.713 | 4.3 | 1.58313 / 59.5 | element 9, asphere |
| 17 | -14.914 | 0.25 | air | asphere |
| 18 | -18.627 | 1.1 | 1.673 / 38.1 | element 10 |
| 19 | 21.196 | 7.01 | 1.497 / 81.5 | element 11 |
| 20 | -21.196 | 12.19 | air |  |
| 21 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.002726 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -1.01028572 | 4.172808E-03 | -2.983095E-03 | 1.471427E-03 | -3.74691E-04 | 3.83127E-05 | 3.27221E-06 | -9.7991E-07 |
| 6 | -0.85956464 | 2.879219E-03 | -1.872856E-03 | 9.58133E-04 | -2.2139E-04 | 2.31617E-05 | -2.19184E-06 | 1.19201E-06 |
| 16 | -0.998975969 | 2.670399E-03 | -3.542972E-03 | 2.32539E-03 | -8.5342E-04 | 1.62868E-04 | -1.3994E-05 | 9.51478E-07 |
| 17 | -1.30740881 | 2.760211E-03 | -2.134844E-03 | 8.89157E-04 | -2.18615E-04 | 4.40523E-05 | -1.27967E-05 | 3.58356E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | -3.45608E-08 | 2.20764E-08 | -4.80817E-10 | -1.81283E-10 | -1.62678E-11 | 5.04739E-12 | -1.24284E-13 |
| 6 | -3.38639E-07 | 2.98476E-08 | 2.40664E-09 | -4.49211E-10 | -1.64421E-12 | -2.11155E-12 | 5.16483E-13 |
| 16 | -3.2431E-07 | 3.76937E-08 | 3.97889E-09 | -8.9748E-10 | 7.91018E-11 | -1.49371E-11 | 1.10275E-12 |
| 17 | -6.09277E-07 | 5.99402E-08 | -5.22003E-09 | 7.24533E-10 | -7.83095E-11 | 6.04584E-12 | -9.60957E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 5 | -2.49737E-14 | 5.96186E-16 | 1.23311E-16 | -5.56254E-18 |
| 6 | 1.38428E-13 | -3.34365E-14 | 2.36129E-15 | -5.45164E-17 |
| 16 | 8.63807E-14 | 8.49054E-16 | -2.19874E-15 | 1.25397E-16 |
| 17 | 1.42732E-13 | -9.8466E-15 | 2.31585E-16 | 1.32029E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.04 | mm | 0.0562 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.5 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 13.2218). The patent means something else, or the number was misread.
