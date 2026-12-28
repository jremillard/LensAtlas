# Zoom lens, 17 elements, 24.8 to 82.5 mm, f/2.92

- lens: US11906716B2/example-3
- source: US11906716B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 82.5
- f_number: 2.92
- half_field_deg: 42.56 to 14.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 24.8 to 82.5 mm at f/2.92, with a half field of 42.56 to 14.17 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.56 | 2 | 25.662 | 9.597 | 6.192 | 2 | 4.901 | 11.755208 |
| 2 | 50 | 2.92 | 22.72 | 21.323 | 7.746 | 5.312 | 11.864 | 3.105 | 4.716 | 21.929193 |
| 3 | 82.5 | 2.92 | 14.17 | 36.906 | 2 | 1.5 | 21.415 | 2 | 2 | 30.775295 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 454.1335 | 2.5 | 1.94594 / 17.98 | element 1 |
| 2 | 158.8346 | 5.629 | 1.816 / 46.59 | element 2 |
| 3 | -1850.8518 | 0.2 | air |  |
| 4 | 62.5732 | 5.149 | 1.816 / 46.59 | element 3 |
| 5 | 111.4228 | d5 | air |  |
| 6 | 143.7538 | 2 | 1.816 / 46.59 | element 4, asphere |
| 7 | 20.1321 | 9.695 | air |  |
| 8 | -48.3009 | 2.346 | 1.883 / 40.66 | element 5 |
| 9 | 156.4679 | 0.2 | air |  |
| 10 | 65.6396 | 6.565 | 1.80518 / 25.45 | element 6 |
| 11 | -42.2522 | 2.354 | air |  |
| 12 | -26.3896 | 1.2 | 1.6968 / 55.52 | element 7 |
| 13 | -61.8795 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 46.9137 | 2.985 | 1.816 / 46.59 | element 8, asphere |
| 16 | 79.9069 | 0.2 | air |  |
| 17 | 56.4482 | 6.543 | 1.49782 / 82.57 | element 9 |
| 18 | -69.0474 | d18 | air |  |
| 19 | 78.4165 | 1.3 | 1.90366 / 31.27 | element 10 |
| 20 | 26.6178 | 9.263 | 1.59319 / 67.9 | element 11 |
| 21 | -58.5857 | d21 | air |  |
| 22 | -29.0948 | 1.2 | 1.801 / 34.92 | element 12 |
| 23 | -53.3089 | 2.957 | air |  |
| 24 | 64.8393 | 6.5 | 1.48749 / 70.32 | element 13 |
| 25 | -36.281 | d25 | air |  |
| 26 | -486.6338 | 2.667 | 1.58887 / 61.13 | element 14 |
| 27 | -77.9833 | d27 | air | asphere |
| 28 | 208.942 | 1.2 | 1.90366 / 31.27 | element 15 |
| 29 | 40.1016 | 3.903 | air |  |
| 30 | -103.698 | 6.199 | 1.84666 / 23.8 | element 16 |
| 31 | -35.7067 | 3.104 | air |  |
| 32 | -19.6292 | 1.5 | 1.816 / 46.59 | element 17, asphere |
| 33 | -40.5502 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.25283E-06 | -2.28156E-09 | -7.12258E-14 | 7.16065E-15 |
| 15 | 0 | -3.75837E-06 | 9.56813E-10 | -1.31531E-12 | 1.97978E-16 |
| 27 | 0 | 1.09037E-05 | -5.09501E-11 | -1.76649E-12 | 1.58609E-14 |
| 32 | 0 | 1.01091E-05 | 1.61408E-08 | 3.76726E-12 | 1.25182E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.56 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.93 | mm | 0.0877 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.78 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
