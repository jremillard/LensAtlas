# Telephoto lens, 19 elements, 194.02 mm, f/2.06

- lens: US11079573B2/table-1
- source: US11079573B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 194.02
- f_number: 2.06
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Rear converter lens and imaging
apparatus". It has 19 elements with spherical surfaces only. The focal length is 194.02 mm at
f/2.06, with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 430.7013 | 7.07 | 1.6727 / 32.1 | element 1 |
| 2 | -727.3321 | 0.4562 | air |  |
| 3 | 165.972 | 10.75 | 1.43875 / 94.66 | element 2 |
| 4 | -1120.2835 | 20.2132 | air |  |
| 5 | 105.9369 | 13.91 | 1.497 / 81.54 | element 3 |
| 6 | -218.34 | 3.16 | 1.83481 / 42.74 | element 4 |
| 7 | 775.7212 | 1.6106 | air |  |
| 8 | 91.4829 | 11.02 | 1.497 / 81.54 | element 5 |
| 9 | -267.53 | 2.72 | 1.91082 / 35.25 | element 6 |
| 10 | 141.8275 | 22.215 | air |  |
| 11 | 266.7587 | 4.11 | 1.80809 / 22.76 | element 7 |
| 12 | -266.7587 | 0.3002 | air |  |
| 13 | 266.7635 | 2 | 1.8 / 29.84 | element 8 |
| 14 | 47.2925 | 9.4871 | air |  |
| 15 | infinity | 18.6296 | air | stop |
| 16 | 61.1684 | 1.81 | 1.54814 / 45.78 | element 9 |
| 17 | 39.38 | 6.6 | 1.6968 / 55.53 | element 10 |
| 18 | infinity | 4.92 | air |  |
| 19 | 36.1305 | 2.3 | 1.60342 / 38.03 | element 11 |
| 20 | 23.9164 | 7.9 | air |  |
| 21 | 415.3848 | 2.28 | 1.95906 / 17.47 | element 12 |
| 22 | -91.476 | 1.51 | 1.734 / 51.47 | element 13 |
| 23 | 42.9219 | 1.89 | air |  |
| 24 | -217.2372 | 1.4 | 1.801 / 34.97 | element 14 |
| 25 | 66.6268 | 3.2077 | air |  |
| 26 | 51.5518 | 3.11 | 1.90366 / 31.31 | element 15 |
| 27 | infinity | 1.0602 | air |  |
| 28 | -77.9583 | 1.4 | 1.80809 / 22.76 | element 16 |
| 29 | 145.8634 | 4.4301 | air |  |
| 30 | 133.6002 | 4.28 | 1.8061 / 40.93 | element 17 |
| 31 | -60.7409 | 0.6043 | air |  |
| 32 | 53.252 | 8.63 | 1.65412 / 39.73 | element 18 |
| 33 | -53.252 | 1.9 | 1.8 / 29.84 | element 19 |
| 34 | 154.3014 | 29.2741 | air |  |
| 35 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 36 | infinity | -0.001129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 194.02 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.15 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
