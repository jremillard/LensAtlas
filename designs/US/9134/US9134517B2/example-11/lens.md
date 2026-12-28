# Zoom lens, 12 elements, 14.29 to 97.89 mm, f/3.9 to 6.46

- lens: US9134517B2/example-11
- source: US9134517B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.29 to 97.89
- f_number: 3.9 to 6.46
- half_field_deg: 41.88 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.29 to 97.89 mm at f/3.9 to
6.46, with a half field of 41.88 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.29 | 3.9 | 41.875 | 0.5 | 12.57 | 2.49 | 4.26 |
| 2 | 37.41 | 5.94 | 16.355 | 10.08 | 5.54 | 4.79 | 16.54 |
| 3 | 97.89 | 6.46 | 6.225 | 25.35 | 0.5 | 6.72 | 16.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.087 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 31 | 3.81 | 1.72916 / 54.68 | element 2 |
| 3 | 130.072 | 0.15 | air |  |
| 4 | 34.318 | 3.43 | 1.734 / 51.47 | element 3 |
| 5 | 163.747 | d5 | air |  |
| 6 | 80.474 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 10.253 | 3.71 | air |  |
| 8 | -30.113 | 0.7 | 1.83481 / 42.71 | element 5 |
| 9 | 182.961 | 0.61 | air |  |
| 10 | 26.395 | 1.94 | 1.95906 / 17.47 | element 6 |
| 11 | -74.362 | 1.26 | air |  |
| 12 | -15.37 | 0.7 | 1.85135 / 40.1 | element 7, conic |
| 13 | -117.084 | d13 | air | asphere |
| 14 | 11.144 | 2.57 | 1.59201 / 67.02 | element 8, asphere |
| 15 | -36.516 | 1.5 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | 14.789 | 0.65 | 1.90366 / 31.32 | element 9 |
| 18 | 6.977 | 3.2 | 1.51633 / 64.14 | element 10 |
| 19 | -18.162 | d19 | air | asphere |
| 20 | -150.324 | 0.7 | 1.72903 / 54.04 | element 11, asphere |
| 21 | 11.716 | d21 | air | asphere |
| 22 | -47.206 | 3.63 | 1.497 / 81.61 | element 12 |
| 23 | -16.557 | 12.64 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -0.012 | 0 | 0 |
| 13 | 0 | -1.4857E-05 | 0 |
| 14 | -1.076 | 4.13203E-05 | 5.55153E-07 |
| 15 | 0 | 1.20138E-04 | 0 |
| 19 | 0 | 7.89666E-05 | 0 |
| 20 | 0 | -2.03794E-04 | -2.33959E-07 |
| 21 | 0 | -2.15303E-04 | -9.23223E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.29 | mm | 0.0572 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.875 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 37.41 | mm | 0.15 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.355 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 97.89 | mm | 0.392 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.225 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
