# Zoom lens, 10 elements, 12.22 to 25.67 mm, f/5.16 to 6.96

- lens: US12809137B2/example-9
- source: US12809137B2
- example: Example 9, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.22 to 25.67
- f_number: 5.16 to 6.96
- half_field_deg: 54.3 to 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 7 aspheric surfaces. The focal length is 12.22 to 25.67
mm at f/5.16 to 6.96, with a half field of 54.3 to 28.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.22 | 5.16 | 54.3 | 20.48 | 5.25 | 0.77 | 25.48 |
| 2 | 17.28 | 5.8 | 39.9 | 9.46 | 4.33 | 1.64 | 29.15 |
| 3 | 25.67 | 6.96 | 28.6 | 1.86 | 1.87 | 2.43 | 36.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.2932 | 1.0002 | 1.48749 / 70.24 | element 1 |
| 2 | 12.4999 | 4.9263 | air |  |
| 3 | 45.8716 | 1.6767 | 1.54436 / 56.03 | element 2, asphere |
| 4 | 10.7063 | 5.7315 | air | asphere |
| 5 | 19.3149 | 3.2097 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 25.4331 | d6 | air | asphere |
| 7 | -20.4673 | 2.2304 | 1.54436 / 56.03 | element 4, asphere |
| 8 | -10.6539 | d8 | air | asphere |
| 9 | infinity | 4.9167 | air | stop |
| 10 | 11.1434 | 2.9303 | 1.43875 / 94.66 | element 5 |
| 11 | -10.2336 | 0.4761 | 1.883 / 39.22 | element 6 |
| 12 | -603.1516 | 1.7041 | air |  |
| 13 | -288.4823 | 2.0725 | 1.60342 / 38.03 | element 7 |
| 14 | -11.0389 | 0.0502 | air |  |
| 15 | 60.2318 | 2.0098 | 1.52841 / 76.45 | element 8 |
| 16 | -16.638 | 0.4998 | 1.72916 / 54.68 | element 9 |
| 17 | -37.7346 | d17 | air | asphere |
| 18 | -135.5969 | 0.4412 | 1.77535 / 50.31 | element 10 |
| 19 | 15.7746 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.460949E-04 | -1.2458317E-06 | 2.8181619E-09 | 0 |
| 4 | 0 | 1.657935E-04 | 6.5067691E-07 | -2.0117588E-08 | -2.7063806E-11 |
| 5 | 0 | -2.2817861E-04 | -7.9652574E-08 | -9.4334848E-09 | 6.7249834E-11 |
| 6 | 0 | -2.3758865E-04 | -4.909103E-07 | 7.1129287E-09 | -1.9223715E-11 |
| 7 | 0 | -4.1132025E-04 | -5.4718127E-06 | -2.017352E-08 | -6.4383003E-09 |
| 8 | 0 | -2.5549446E-04 | -3.6337742E-06 | 2.4117375E-09 | -3.5250322E-09 |
| 17 | 0 | 1.4348698E-04 | 9.3304013E-07 | -2.0844378E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.22 | mm | 0.0489 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.48 | mm | 0.102 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 17.28 | mm | 0.0691 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.15 | mm | 0.117 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 25.67 | mm | 0.103 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.13 | mm | 0.145 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
