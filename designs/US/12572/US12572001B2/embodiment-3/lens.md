# Zoom lens, 13 elements, 9.97 to 14.64 mm, f/3.5 to 4.23

- lens: US12572001B2/embodiment-3
- source: US12572001B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.97 to 14.64
- f_number: 3.5 to 4.23
- half_field_deg: 49.63 to 41.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 9.97 to 14.64 mm at f/3.5
to 4.23, with a half field of 49.63 to 41.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.97 | 3.5 | 49.63 | 10.09 | 1.44 | 5.42 | 0.99 | 10.06 |
| 2 | 12.66 | 3.94 | 44.83 | 4.76 | 2.18 | 4.68 | 3 | 12.25 |
| 3 | 14.64 | 4.23 | 41.54 | 1.89 | 2.76 | 4.11 | 4 | 14.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.248 | 2.62 | 1.51633 / 64.1 | element 1 |
| 2 | 140 | 0.15 | air |  |
| 3 | 26.292 | 0.8 | 1.90043 / 37.4 | element 2 |
| 4 | 10.697 | 3.2 | air |  |
| 5 | 60.521 | 0.8 | 1.95375 / 32.3 | element 3 |
| 6 | 10.056 | 3.71 | air |  |
| 7 | -25.717 | 0.8 | 1.497 / 81.5 | element 4 |
| 8 | 14.607 | 4.06 | 1.90366 / 31.3 | element 5 |
| 9 | -55.225 | d9 | air |  |
| 10 | -101.139 | 2.2 | 1.48749 / 70.2 | element 6 |
| 11 | -21.879 | 2.89 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | 13.538 | 5.13 | 1.48749 / 70.2 | element 7 |
| 14 | -10.601 | 1 | 1.7725 / 49.6 | element 8 |
| 15 | -22.35 | 3.58 | air |  |
| 16 | 20.04 | 0.7 | 1.90043 / 37.4 | element 9 |
| 17 | 8.853 | 4.71 | 1.497 / 81.5 | element 10 |
| 18 | -21.1 | d18 | air |  |
| 19 | -19.295 | 0.7 | 1.91082 / 35.3 | element 11 |
| 20 | -100.891 | d20 | air |  |
| 21 | -24.999 | 1.5 | 1.5311 / 55.9 | element 12, asphere |
| 22 | -26.775 | d22 | air | asphere |
| 23 | -182.094 | 4.42 | 1.60311 / 60.6 | element 13 |
| 24 | -22 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -1.91538E-04 | 5.07567E-06 | -8.17417E-08 | 5.32571E-10 |
| 22 | 0 | -6.30674E-05 | 4.22634E-06 | -5.18522E-08 | 2.90202E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.97 | mm | 0.0399 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.06 | mm | 0.0402 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.63 deg, position 1 | 11.72 | mm | 0.234 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.66 | mm | 0.0506 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.83 deg, position 2 | 12.58 | mm | 0.252 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.25 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 14.64 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 41.54 deg, position 3 | 12.97 | mm | 0.259 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.31 | mm | 0.0572 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful values** `ih_1` (calculated 10.2141), `ih_2` (calculated 11.6361), `ih_3` (calculated
  12.3534): the printed height is that without distortion.
