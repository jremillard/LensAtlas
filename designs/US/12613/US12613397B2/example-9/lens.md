# Camera lens, 14 elements, 56.66 mm, f/1.75

- lens: US12613397B2/example-9
- source: US12613397B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.66
- f_number: 1.75
- half_field_deg: 25.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.66 mm at f/1.75, with a half field of
25.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.501 | 1.5004 | 1.77592 / 29.53 | element 1 |
| 2 | 61.5344 | 3.5005 | air |  |
| 3 | 78.1408 | 7.7883 | 1.92804 / 35.2 | element 2 |
| 4 | -63.7904 | 9.08 | air |  |
| 5 | 52.9119 | 6.0001 | 1.497 / 81.54 | element 3 |
| 6 | -160.5984 | 4.6399 | air |  |
| 7 | -221.29 | 2.5309 | 1.56448 / 62.52 | element 4 |
| 8 | -82.3543 | 1.2105 | 1.7888 / 28.43 | element 5 |
| 9 | 28.8519 | 4.089 | 2.00272 / 19.32 | element 6 |
| 10 | 85.1135 | 4.4229 | air |  |
| 11 | infinity | 4.9244 | air | stop |
| 12 | -45.5044 | 1.5003 | 1.77569 / 50.43 | element 7, asphere |
| 13 | -57.0757 | 1.5711 | air | asphere |
| 14 | -38.4878 | 1.2705 | 1.5898 / 39.02 | element 8 |
| 15 | 53.1569 | 6.5197 | 1.69563 / 56.72 | element 9 |
| 16 | -39.5618 | 0.5005 | air |  |
| 17 | -815.3912 | 1.25 | 1.632 / 34.86 | element 10 |
| 18 | 51.2051 | 10.0103 | 1.497 / 81.54 | element 11 |
| 19 | -31.3936 | 1.5 | air |  |
| 20 | 54.3351 | 7.0963 | 1.97058 / 30.94 | element 12 |
| 21 | -82.7481 | 1.5104 | 1.738 / 32.33 | element 13 |
| 22 | 30.2278 | 11.7693 | air |  |
| 23 | -129.4484 | 3.3179 | 1.68948 / 31.02 | element 14, asphere |
| 24 | 1770.613 | 17.5024 | air | asphere |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.1025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.1254829E-07 | 1.0942583E-08 | -3.6270204E-11 | -9.7745712E-14 | -4.2644969E-16 | 3.7859614E-19 | 9.2818476E-21 |
| 13 | 0 | 1.0256715E-05 | 1.4345714E-08 | 1.5201345E-11 | -2.5640286E-13 | -4.0303831E-16 | 2.1184988E-18 | 6.1927584E-21 |
| 23 | 0 | -3.5841263E-05 | 4.0072728E-08 | -1.5619767E-10 | 4.027766E-13 | -6.325535E-16 | -8.7255408E-19 | 2.7326649E-21 |
| 24 | 0 | -3.4327199E-05 | 3.8082172E-08 | -4.9820793E-11 | -7.0011533E-14 | 3.7726709E-16 | -5.7212545E-19 | -1.4526951E-22 |

| surface | A18 | A20 |
|---|---|---|
| 12 | -4.847155E-23 | 1.0408949E-25 |
| 13 | -3.0825363E-23 | 3.568611E-26 |
| 23 | 9.5716566E-25 | -6.5038608E-27 |
| 24 | 1.0353526E-24 | -5.6582908E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.66 | mm | 0.227 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.71 | mm | 0.0828 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
