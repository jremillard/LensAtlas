# Zoom lens, 11 elements, 3.97 to 76.12 mm, f/2.81 to 6.97

- lens: US9013803B2/example-1
- source: US9013803B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.97 to 76.12
- f_number: 2.81 to 6.97
- half_field_deg: 37.97 to 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 10 aspheric surfaces. The focal length is 3.97 to 76.12 mm at
f/2.81 to 6.97, with a half field of 37.97 to 2.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.97 | 2.81 | 37.965 | 0.25 | 13.41 | 1.6 | 2.38 | 2.96 |
| 2 | 17.37 | 4.98 | 9.38 | 8.51 | 5.29 | 3.976 | 9.184 | 1.9 |
| 3 | 76.12 | 6.97 | 2.22 | 15.7 | 0.5 | 4.53 | 14.82 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.303 | 0.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.054 | 0.1 | air |  |
| 3 | 11.627 | 3.72 | 1.43875 / 94.93 | element 2, asphere |
| 4 | -44.812 | d4 | air | asphere |
| 5 | -70.538 | 0.4 | 1.883 / 40.8 | element 3 |
| 6 | 5.656 | 1.71 | air |  |
| 7 | infinity | 6.7 | 2.001 / 29.13 |  |
| 8 | infinity | 0.49 | air |  |
| 9 | -13.724 | 0.5 | 1.53071 / 55.69 | element 4, asphere |
| 10 | 9.583 | 0.37 | air | asphere |
| 11 | 14.974 | 1.3 | 1.94595 / 17.98 | element 5 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 5.18 | 2.13 | 1.6779 / 54.89 | element 6, asphere |
| 15 | -16.083 | 0.1 | air | asphere |
| 16 | 9.977 | 1.68 | 1.59282 / 68.63 | element 7 |
| 17 | -8 | 0.4 | 1.91082 / 35.25 | element 8 |
| 18 | 3.586 | 0.39 | air |  |
| 19 | 4.992 | 1.69 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -14.186 | d20 | air | asphere |
| 21 | -18.869 | 0.4 | 1.51742 / 52.43 | element 10 |
| 22 | 9.224 | d22 | air |  |
| 23 | -166.85 | 2.34 | 1.53071 / 55.69 | element 11, asphere |
| 24 | -6.251 | d24 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.31603E-05 | -2.09934E-07 | -1.24908E-10 | 0 |
| 4 | 0 | 2.459E-05 | -6.3E-08 | 1.5875E-09 | 0 |
| 9 | 0 | 9.64865E-04 | -6.08359E-05 | 1.94676E-06 | 0 |
| 10 | 0 | 3.12555E-04 | -6.48811E-05 | 2.30921E-06 | 0 |
| 14 | 0 | -3.47077E-04 | 6.54444E-06 | -8.33188E-07 | 0 |
| 15 | 0 | 1.17143E-03 | -3.01009E-05 | 2.20031E-07 | 0 |
| 19 | 0 | 2.1438E-03 | 8.24279E-06 | -5.84568E-06 | 0 |
| 20 | 0 | 2.96958E-04 | 8.26585E-05 | -8.63939E-06 | 0 |
| 23 | 0 | -1.07467E-03 | 1.65913E-05 | 9.1595E-07 | -1.93203E-08 |
| 24 | 0 | 3.23225E-04 | 2.02201E-05 | 4.39475E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.97 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.965 deg, position 1 | 2.7 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.37 | mm | 0.0695 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.38 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 76.12 | mm | 0.304 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
