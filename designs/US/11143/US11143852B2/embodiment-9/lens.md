# Zoom lens, 13 elements, 17.5 to 27.5 mm, f/2.9

- lens: US11143852B2/embodiment-9
- source: US11143852B2
- example: Embodiment 9, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 27.5
- f_number: 2.9
- half_field_deg: 52.48 to 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 13
elements and 5 aspheric surfaces. The focal length is 17.5 to 27.5 mm at f/2.9, with a half field of
52.48 to 37.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 2.9001 | 52.4786 | 16.9527 | 1.5 | 5.7254 | 13.6467 |
| 2 | 22 | 2.9001 | 44.6024 | 8.2625 | 1.9253 | 6.1609 | 16.8485 |
| 3 | 27.5 | 2.9001 | 37.502 | 1.2 | 2.5717 | 6.1329 | 20.736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.8 | 1.72916 / 54.67 | element 1 |
| 2 | 17.6846 | 3.4244 | air |  |
| 3 | 32.7014 | 1.7 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 16.4714 | 9.7187 | air | asphere |
| 5 | -39.4214 | 1 | 1.497 / 81.61 | element 3 |
| 6 | 70.1772 | 0.15 | air |  |
| 7 | 35.7604 | 5.4096 | 1.62004 / 36.26 | element 4 |
| 8 | -72.8884 | d8 | air |  |
| 9 | 40.9225 | 0.8 | 1.861 / 37.1 | element 5, asphere |
| 10 | 17.9883 | 4.3722 | 1.61772 / 49.81 | element 6 |
| 11 | -123.5638 | 7.9809 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 24.897 | 4.7951 | 1.53775 / 74.7 | element 7 |
| 14 | -64.3209 | 0.15 | air |  |
| 15 | 23.9008 | 0.8 | 1.883 / 40.8 | element 8 |
| 16 | 11.4921 | 6.8076 | 1.497 / 81.61 | element 9 |
| 17 | -40.4592 | d17 | air |  |
| 18 | 351.1231 | 0.7 | 1.48749 / 70.24 | element 10 |
| 19 | 15.963 | d19 | air |  |
| 20 | 32.6679 | 5.8277 | 1.51823 / 58.9 | element 11 |
| 21 | -16.2745 | 0.15 | air |  |
| 22 | -21.5991 | 0.8 | 1.734 / 51.47 | element 12 |
| 23 | 157.9588 | 2.8368 | air |  |
| 24 | -56.5696 | 1.3 | 1.88202 / 37.22 | element 13, asphere |
| 25 | -223.9375 | d25 | air | asphere |
| 26 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.3554 | 5.63471E-05 | -3.26682E-07 | 1.00072E-09 | -1.17701E-12 | -1.88438E-15 |
| 4 | 0.1008 | 5.42937E-05 | -3.06529E-07 | -3.63644E-10 | 8.32643E-12 | -3.46288E-14 |
| 9 | 0 | -9.28259E-06 | -1.77863E-08 | 1.08966E-10 | -3.75312E-13 | 0 |
| 24 | 0 | -2.38929E-04 | 1.22551E-06 | -8.20489E-09 | 4.12193E-11 | -1.28092E-13 |
| 25 | 0 | -1.94636E-04 | 1.35828E-06 | -7.50619E-09 | 3.21968E-11 | -6.85586E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.4786 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 27.5 | mm | 0.11 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
