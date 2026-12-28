# Zoom lens, 18 elements, 48.42 to 127.79 mm, f/2.88 to 2.89

- lens: US12809140B2/example-1
- source: US12809140B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.42 to 127.79
- f_number: 2.88 to 2.89
- half_field_deg: 17 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 2 aspheric surfaces. The focal length is 48.42 to 127.79 mm at f/2.88 to 2.89, with a
half field of 17 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 48.42 | 2.88 | 17 | 2.7071 | 20.7702 | 1.9999 | 4.9997 |
| 2 | 74.53 | 2.88 | 10.7 | 18.0754 | 14.5243 | 2.3969 | 5.2928 |
| 3 | 127.79 | 2.89 | 6.2 | 29.5806 | 2.9796 | 3.3398 | 7.7602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.3894 | 2.2498 | 1.91082 / 35.25 | element 1 |
| 2 | 61.916 | 8.1973 | 1.497 / 81.54 | element 2 |
| 3 | -274.7607 | 0.2002 | air |  |
| 4 | 62.3341 | 8.5002 | 1.43875 / 94.66 | element 3 |
| 5 | -499.9508 | d5 | air |  |
| 6 | -567.6755 | 2.4999 | 1.57099 / 50.8 | element 4 |
| 7 | 37.8542 | 4.9998 | air |  |
| 8 | -62.3122 | 1.3098 | 1.497 / 81.54 | element 5 |
| 9 | 50.6016 | 3.4998 | 1.963 / 24.11 | element 6 |
| 10 | 289.0587 | 16.1955 | air |  |
| 11 | -64.8481 | 1.1002 | 1.58913 / 61.13 | element 7 |
| 12 | 864.0494 | 1.6295 | air |  |
| 13 | -57.8552 | 1.0002 | 1.5168 / 64.2 | element 8 |
| 14 | 356.821 | d14 | air |  |
| 15 | infinity | 1.2998 | air | stop |
| 16 | 43.377 | 6.3526 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -43.1162 | 2.7054 | air | asphere |
| 18 | 95.205 | 8.1432 | 1.43875 / 94.66 | element 10 |
| 19 | -24.9998 | 1.0101 | 1.56732 / 42.82 | element 11 |
| 20 | -31.3338 | 0.1 | air |  |
| 21 | -3866.5265 | 4.3181 | 1.497 / 81.54 | element 12 |
| 22 | -41.006 | d22 | air |  |
| 23 | -155.8406 | 3.7939 | 1.83481 / 42.74 | element 13 |
| 24 | -31.9858 | 0.9598 | 1.72047 / 34.71 | element 14 |
| 25 | 33.0734 | 8.3679 | air |  |
| 26 | -80.4775 | 0.9998 | 1.8515 / 40.78 | element 15 |
| 27 | 51.6572 | d27 | air |  |
| 28 | 58.8331 | 4.8108 | 1.80518 / 25.42 | element 16 |
| 29 | -60.4693 | 10 | air |  |
| 30 | -71.0811 | 5.5098 | 1.48749 / 70.24 | element 17 |
| 31 | -21.5513 | 1.0002 | 1.95375 / 32.32 | element 18 |
| 32 | -51.2427 | 20.054 | air |  |
| 33 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 34 | infinity | 1.0219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0 | -1.2419408E-05 | 5.6164927E-09 | -3.626567E-11 | -2.1952852E-13 | 3.6696294E-16 | -7.2818234E-19 | -1.0418293E-20 |
| 17 | 0 | 1.2035504E-05 | 1.0843346E-08 | -4.2052493E-11 | 3.749907E-14 | -3.0837923E-16 | -1.5237933E-18 | -3.3319023E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.42 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 22.92 | mm | 0.0917 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 74.53 | mm | 0.298 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.92 | mm | 0.0917 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 127.79 | mm | 0.511 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 22.92 | mm | 0.0917 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
