# Telephoto lens, 17 elements, 290.922 mm, f/2.89

- lens: US12379572B2/example-1
- source: US12379572B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 290.922
- f_number: 2.89
- half_field_deg: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 17 elements with spherical surfaces only. The focal length is 290.922 mm at f/2.89, with a half
field of 2.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.57988 | 8.25 | 1.48749 / 70.44 | element 1 |
| 2 | infinity | 50 | air |  |
| 3 | 208.18521 | 6.25 | 1.48749 / 70.44 | element 2 |
| 4 | infinity | 37.5 | air |  |
| 5 | 86.53083 | 9.566 | 1.437 / 95.1 | element 3 |
| 6 | -526.58055 | 2 | 1.7495 / 35.33 | element 4 |
| 7 | 230.81824 | 5.672 | air |  |
| 8 | 37.25124 | 9.048 | 1.437 / 95.1 | element 5 |
| 9 | 74.17008 | 1.278 | 1.65412 / 39.68 | element 6 |
| 10 | 34.47194 | 10.389 | air |  |
| 11 | -316.12993 | 1.26 | 1.7888 / 28.43 | element 7 |
| 12 | 87.73991 | 4.14 | 1.92286 / 20.88 | element 8 |
| 13 | 710.52711 | 22.34 | air |  |
| 14 | 74.22574 | 4.396 | 1.48749 / 70.44 | element 9 |
| 15 | infinity | 18.095 | air |  |
| 16 | 59.76965 | 2.942 | 1.86966 / 20.02 | element 10 |
| 17 | 186.06475 | 1.01 | 1.7495 / 35.33 | element 11 |
| 18 | 32.43849 | 1.407 | air |  |
| 19 | 60.90904 | 1.5 | 1.92119 / 23.96 | element 12 |
| 20 | 32.46815 | 2.997 | 1.497 / 81.61 | element 13 |
| 21 | 203.0727 | 1.567 | air |  |
| 22 | infinity | 1.5 | air | stop |
| 23 | 144.84558 | 3.036 | 1.80518 / 25.46 | element 14 |
| 24 | -38.36255 | 1 | 1.8061 / 40.73 | element 15 |
| 25 | 44.42132 | 2.069 | air |  |
| 26 | -90.79207 | 1 | 1.92286 / 20.88 | element 16 |
| 27 | -249.79102 | 23.037 | air |  |
| 28 | 77.33599 | 3.75 | 1.8707 / 40.73 | element 17 |
| 29 | -145.11248 | 42.744 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 2.383 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 290.922 | mm | 1.16 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 47.006 | mm | 0.188 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Table 2 prints 2ω = 6.2° but Table 11 prints ω = 2.79°; the half field follows Table 11.
