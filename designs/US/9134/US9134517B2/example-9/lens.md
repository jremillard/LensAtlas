# Zoom lens, 12 elements, 14.28 to 97.91 mm, f/4.1 to 6.49

- lens: US9134517B2/example-9
- source: US9134517B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 97.91
- f_number: 4.1 to 6.49
- half_field_deg: 41.76 to 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 14.28 to 97.91 mm at f/4.1 to
6.49, with a half field of 41.76 to 6.29 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 4.1 | 41.755 | 0.5 | 12.8 | 2.79 | 3.69 |
| 2 | 37.4 | 5.78 | 16.16 | 12.71 | 5.96 | 5.33 | 14 |
| 3 | 97.91 | 6.49 | 6.29 | 26.29 | 0.5 | 7.97 | 16.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 32.697 | 0.2 | air |  |
| 3 | 32.754 | 3.97 | 1.741 / 52.64 | element 2 |
| 4 | 144.902 | 0.15 | air |  |
| 5 | 38.443 | 3.27 | 1.72916 / 54.68 | element 3 |
| 6 | 176.544 | d6 | air |  |
| 7 | 82.861 | 0.7 | 1.83481 / 42.71 | element 4 |
| 8 | 10.825 | 3.66 | air |  |
| 9 | -30.677 | 0.7 | 1.7725 / 49.6 | element 5 |
| 10 | 60.221 | 0.83 | air |  |
| 11 | 24.497 | 1.62 | 1.94595 / 17.98 | element 6 |
| 12 | -213.236 | 1.39 | air |  |
| 13 | -16.012 | 0.7 | 1.816 / 46.62 | element 7 |
| 14 | -67.513 | d14 | air |  |
| 15 | 11.004 | 2.93 | 1.59201 / 67.02 | element 8, asphere |
| 16 | -23.395 | 1.8 | air | asphere |
| 17 | infinity | 1.2 | air | stop |
| 18 | 31.846 | 0.65 | 1.90366 / 31.32 | element 9 |
| 19 | 7.861 | 3.09 | 1.51823 / 58.9 | element 10 |
| 20 | -15.403 | d20 | air |  |
| 21 | -79.786 | 0.9 | 1.52542 / 55.78 | element 11, asphere |
| 22 | 11.017 | d22 | air | asphere |
| 23 | -45.414 | 3.88 | 1.51742 / 52.43 | element 12 |
| 24 | -15.876 | 12.64 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -1.36 | 3.34664E-05 | 6.49603E-07 |
| 16 | 0 | 1.4858E-04 | 0 |
| 21 | 0 | -2.75069E-04 | 0 |
| 22 | 0 | -2.85405E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.755 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 37.4 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.16 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 97.91 | mm | 0.392 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.29 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
