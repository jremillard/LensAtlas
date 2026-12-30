# Zoom lens, 13 elements, 70 to 300 mm, f/4.2 to 7.2

- lens: US12372764B2/example-3
- source: US12372764B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 300
- f_number: 4.2 to 7.2
- half_field_deg: 17.17 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 70 to 300 mm at f/4.2 to
7.2, with a half field of 17.17 to 4.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 70 | 4.2 | 17.17 | 4.56 | 41.56 | 19.67 | 1 | 38.95 | 23.56 |
| 2 | 149.64 | 6.04 | 8.23 | 34.02 | 24.34 | 11.78 | 4.23 | 21.92 | 62.47 |
| 3 | 300 | 7.2 | 4.12 | 66.82 | 5.16 | 3.01 | 7.82 | 3.52 | 105.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.901 | 5 | 1.48749 / 70.2 | element 1 |
| 2 | -5116.308 | 0.15 | air |  |
| 3 | 96.485 | 1.9 | 1.8061 / 40.7 | element 2 |
| 4 | 38.718 | 5.96 | 1.5941 / 60.5 | element 3 |
| 5 | 151.108 | d5 | air |  |
| 6 | -138.145 | 1 | 1.755 / 52.3 | element 4 |
| 7 | 25.532 | 2.85 | 2.0509 / 26.9 | element 5 |
| 8 | 44.316 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 40.918 | 3.54 | 1.5941 / 60.5 | element 6 |
| 11 | -110.268 | 5.49 | air |  |
| 12 | -40.305 | 1.3 | 2.00069 / 25.5 | element 7 |
| 13 | -86.998 | d13 | air |  |
| 14 | -32.977 | 2.71 | 1.5941 / 60.5 | element 8 |
| 15 | -19.917 | 0.36 | air |  |
| 16 | -28.313 | 2.5 | 1.6804 / 18.1 | element 9, asphere |
| 17 | -28.575 | d17 | air | asphere |
| 18 | 43.49 | 1 | 1.84666 / 23.8 | element 10 |
| 19 | 34.968 | 2.47 | 1.497 / 81.5 | element 11 |
| 20 | 73.461 | d20 | air |  |
| 21 | 1108.89 | 3.1 | 1.92119 / 24 | element 12 |
| 22 | -60.469 | 0.95 | 1.83481 / 42.7 | element 13 |
| 23 | 47.468 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -6.21812E-05 | -6.99576E-08 | -9.13103E-11 | -2.47166E-12 | 1.49716E-14 |
| 17 | 0 | -4.63866E-05 | -2.29469E-08 | -7.19123E-11 | -7.36741E-13 | 5.69474E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.56 | mm | 0.0942 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.17 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 149.64 | mm | 0.599 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.47 | mm | 0.25 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.23 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 105.22 | mm | 0.421 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.12 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.3355), `ih_3` (calculated 22.099): the printed height is
  that without distortion.
- Corrected on 2026-12-30: the Abbe number of surface 18 is 23.8, not 73.8. The patent prints 73.8.
  Of 2368 patents in LensAtlas with this index, 2365 print an Abbe number within 0.25 of 23.8. The
  focus for blue and red light (486 and 656 nm) then differs by 0.18 % of the focal length instead
  of 1.4 %.
