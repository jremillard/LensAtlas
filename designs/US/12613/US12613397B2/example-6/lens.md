# Camera lens, 13 elements, 56.67 mm, f/1.75

- lens: US12613397B2/example-6
- source: US12613397B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.67
- f_number: 1.75
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 56.67 mm at f/1.75, with a half field of 26
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3395.1569 | 2.1 | 1.51742 / 52.15 | element 1 |
| 2 | 58.1682 | 6.4667 | air |  |
| 3 | 74.0322 | 3.5505 | 1.77535 / 50.3 | element 2 |
| 4 | 153.3942 | 15.42 | air |  |
| 5 | 42.4814 | 4.2313 | 2.00069 / 25.46 | element 3 |
| 6 | 130.7358 | 4.3112 | air |  |
| 7 | 33.8928 | 5.3234 | 1.497 / 81.61 | element 4 |
| 8 | 848.1439 | 1.5 | 1.84666 / 23.84 | element 5 |
| 9 | 30.8686 | 5.6532 | air |  |
| 10 | infinity | 3.2952 | air | stop |
| 11 | -1998.5918 | 2.3248 | 1.80225 / 45.45 | element 6, asphere |
| 12 | -34995.5964 | 0.3024 | air | asphere |
| 13 | -142.3892 | 1.5 | 1.5927 / 35.45 | element 7 |
| 14 | 24.1595 | 10.2742 | 1.55032 / 75.5 | element 8 |
| 15 | -27.6669 | 0.6305 | air |  |
| 16 | -28.049 | 1.52 | 1.77047 / 29.74 | element 9 |
| 17 | 42.2219 | 7.4809 | 1.902 / 25.26 | element 10 |
| 18 | -41.4373 | 1.5 | air |  |
| 19 | 54.6186 | 12.3453 | 1.8485 / 43.79 | element 11 |
| 20 | -49.7007 | 1.52 | 1.59551 / 39.22 | element 12 |
| 21 | 37.3059 | 7.9438 | air |  |
| 22 | -76.8164 | 2.5455 | 1.68948 / 31.02 | element 13, asphere |
| 23 | -1406.3294 | 17.3369 | air | asphere |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.0569 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.0370108E-05 | -2.2837244E-08 | 1.5881928E-10 | -2.7238168E-13 |
| 12 | 0 | -1.4890456E-05 | -1.4092898E-08 | 1.4530204E-10 | -2.5033093E-13 |
| 22 | 0 | -2.5350781E-05 | 5.0780164E-08 | -5.4993528E-11 | 4.3033371E-14 |
| 23 | 0 | -2.0566239E-05 | 5.3699159E-08 | -5.6857976E-11 | 4.1725261E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.67 | mm | 0.227 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.5 | mm | 0.082 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
