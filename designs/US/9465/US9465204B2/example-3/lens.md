# Zoom lens, 8 elements, 14.233 to 41.282 mm, f/3.64 to 5.74

- lens: US9465204B2/example-3
- source: US9465204B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.233 to 41.282
- f_number: 3.64 to 5.74
- half_field_deg: 41.2 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 8 aspheric surfaces. The focal length is 14.233 to 41.282 mm at f/3.64
to 5.74, with a half field of 41.2 to 14.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.233 | 3.64 | 41.2 | 17.971 | 1.857 | 7.634 |
| 2 | 24.25 | 4.518 | 24.75 | 7.749 | 5.158 | 12.765 |
| 3 | 41.282 | 5.738 | 14.55 | 0.7 | 11.607 | 15.367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.756 | 0.5 | 1.804 / 46.57 | element 1 |
| 2 | 9.825 | 3.87 | air |  |
| 3 | -59.361 | 0.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 20.071 | 0.344 | air | asphere |
| 5 | 12.459 | 2.108 | 1.63493 / 23.9 | element 3, asphere |
| 6 | 33.129 | d6 | air | asphere |
| 7 | 11.351 | 2.578 | 1.8061 / 40.88 | element 4, asphere |
| 8 | -73.783 | 1 | air | asphere |
| 9 | infinity | 0.961 | air | stop |
| 10 | 54.984 | 0.519 | 1.8 / 29.84 | element 5 |
| 11 | 6.363 | 3.937 | 1.497 / 81.54 | element 6 |
| 12 | -18.99 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -38.199 | 0.525 | 1.53071 / 55.69 | element 7, asphere |
| 15 | 13.061 | d15 | air | asphere |
| 16 | 72.188 | 3.692 | 1.762 / 40.1 | element 8 |
| 17 | -35.038 | 14.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.6345E-05 | -5.0207E-07 | 2.1595E-09 |
| 4 | 0 | -2.26E-05 | 0 | 0 |
| 5 | 0 | -8.7714E-05 | 0 | 0 |
| 6 | 0 | 4.829E-06 | -4.7938E-07 | 2.6845E-09 |
| 7 | 0 | -3.2E-05 | -3.6289E-07 | -3E-09 |
| 8 | 0 | 7.2057E-05 | -4.5933E-07 | 0 |
| 14 | 0 | 2.8473E-05 | 2.1654E-06 | 0 |
| 15 | 0 | 5.6057E-05 | 4.7498E-07 | -1.1679E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.233 | mm | 0.0569 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.481 | mm | 0.0579 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.481 | mm | 0.0579 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.282 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.481 | mm | 0.0579 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
