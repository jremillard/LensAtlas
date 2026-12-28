# Wide-angle lens, 13 elements, 14.4 mm, f/1.83

- lens: US11016274B2/embodiment-3
- source: US11016274B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.4
- f_number: 1.83
- half_field_deg: 56.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 5 aspheric surfaces. The focal length is 14.4 mm at
f/1.83, with a half field of 56.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1180.079 | 2.32 | 1.58913 / 61.1 | element 1, asphere |
| 2 | 23.017 | 16.52 | air | asphere |
| 3 | 83.14 | 1.88 | 1.9027 / 31 | element 2 |
| 4 | 22.277 | 8.43 | air | asphere |
| 5 | -44.215 | 1.55 | 1.59522 / 67.7 | element 3 |
| 6 | 125.005 | 4.81 | 1.673 / 38.1 | element 4 |
| 7 | -100.005 | 0.5 | air |  |
| 8 | 36.421 | 6.55 | 1.883 / 40.8 | element 5, asphere |
| 9 | -61.097 | 1.89 | air |  |
| 10 | -488.884 | 3.57 | 1.883 / 40.8 | element 6 |
| 11 | -46.62 | 1.5 | 1.53775 / 74.7 | element 7 |
| 12 | 19.625 | 3.84 | air |  |
| 13 | -76.613 | 1.48 | 1.59522 / 67.7 | element 8 |
| 14 | 76.613 | 0.2 | air |  |
| 15 | 22.009 | 7.35 | 1.51742 / 52.4 | element 9 |
| 16 | -37.419 | 1.24 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | -318.985 | 8.2 | 1.48749 / 70.2 | element 10 |
| 19 | -13.949 | 1.28 | 1.95375 / 32.3 | element 11 |
| 20 | 394.905 | 0.19 | air |  |
| 21 | 40.646 | 9.16 | 1.497 / 81.5 | element 12 |
| 22 | -21.348 | 0.2 | air |  |
| 23 | 2812.935 | 3.93 | 1.53775 / 74.7 | element 13, asphere |
| 24 | -33.043 | 38.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.18326E-04 | 1.77329E-05 | -2.67106E-06 | 4.29632E-08 | 3.28702E-09 | -1.41065E-10 | 3.31429E-12 |
| 2 | 0 | 8.75395E-04 | -5.01644E-05 | 7.23629E-06 | -8.26105E-07 | 4.49034E-08 | -5.49574E-10 | -7.56304E-11 |
| 4 | -0.489671 | 0 | 1.65012E-05 | 0 | 5.86757E-08 | 0 | 5.90271E-11 | 0 |
| 8 | -3.35493 | 1.4804E-04 | -6.43318E-05 | 1.63014E-05 | -2.31953E-06 | 1.22964E-07 | 1.16082E-08 | -2.09983E-09 |
| 23 | -81563500 | 0 | -2.35386E-05 | 0 | 7.47806E-08 | 0 | -2.5273E-09 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.12083E-13 | 8.43003E-16 | 7.31084E-17 | -1.05966E-18 | 4.81227E-20 | -3.34316E-21 | 5.31826E-23 |
| 2 | 7.02471E-13 | 4.4775E-13 | -2.92132E-14 | 9.35061E-16 | -3.83423E-17 | 1.54421E-18 | -2.41715E-20 |
| 4 | 2.25842E-12 | 0 | -6.5949E-15 | 0 | 0 | 0 | 0 |
| 8 | 7.55857E-11 | 7.20122E-12 | -9.91206E-13 | 6.76922E-14 | -3.71235E-15 | 1.42056E-16 | -2.44263E-18 |
| 23 | 3.40711E-11 | 0 | -2.66461E-13 | 0 | 1.06605E-15 | 0 | -1.71741E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4 | mm | 0.0576 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.79 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.35 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
