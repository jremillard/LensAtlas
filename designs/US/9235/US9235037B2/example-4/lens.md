# Zoom lens, 9 elements, 12.24 to 58.8 mm, f/3.57 to 6.41

- lens: US9235037B2/example-4
- source: US9235037B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 58.8
- f_number: 3.57 to 6.41
- half_field_deg: 45.5 to 10.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 9 aspheric surfaces. The focal length is 12.24 to 58.8 mm at f/3.57 to
6.41, with a half field of 45.5 to 10.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 12.24 | 3.57 | 45.5 | 31.436 | 1.351 | 7.902 |
| 2 | 26.827 | 4.67 | 22.15 | 10.836 | 6.338 | 14.771 |
| 3 | 58.8 | 6.411 | 10.65 | 0.432 | 16.232 | 24.024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.574 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 11.62 | 6.331 | air |  |
| 3 | 336.342 | 1 | 1.6779 / 54.89 | element 2, asphere |
| 4 | 20.395 | 0.7 | air | asphere |
| 5 | 29.66 | 2.425 | 1.92286 / 20.88 | element 3 |
| 6 | 117.997 | d6 | air |  |
| 7 | 13.389 | 3.142 | 1.80139 / 45.45 | element 4, asphere |
| 8 | -150.876 | 1.1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 41.539 | 0.8 | 1.85026 / 32.27 | element 5 |
| 11 | 7.932 | 4.724 | 1.497 / 81.54 | element 6 |
| 12 | -21.295 | 0 | air | asphere |
| 13 | infinity | d13 | air |  |
| 14 | 179.666 | 1.024 | 1.61293 / 37 | element 7 |
| 15 | -111.032 | 0.929 | air |  |
| 16 | -42.967 | 1 | 1.72903 / 54.04 | element 8, asphere |
| 17 | 16.268 | d17 | air | asphere |
| 18 | -647.715 | 3.744 | 1.72903 / 54.04 | element 9, asphere |
| 19 | -27.101 | 14.201 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.6269E-04 | 6.5776E-06 | -7.412E-08 | 4.5851E-10 | -1.2126E-12 |
| 4 | 0 | -4.1038E-04 | 7.116E-06 | -8.4794E-08 | 5.4616E-10 | -1.5066E-12 |
| 7 | 0 | -1.9874E-05 | -1.1876E-07 | 1.0444E-08 | -7.8229E-11 | 0 |
| 8 | 0 | 5.3496E-05 | 4.5115E-08 | 7.8811E-09 | -8.2069E-11 | 0 |
| 12 | 0 | -1.4845E-05 | -2.2847E-07 | 0 | 0 | 0 |
| 16 | 0 | 4.8248E-04 | -2.1341E-05 | 7.3065E-07 | -1.0038E-08 | 0 |
| 17 | 0 | 5.4853E-04 | -2.0589E-05 | 6.4057E-07 | -7.7778E-09 | 0 |
| 18 | 0 | -1.7591E-06 | 2.6088E-07 | 4.5581E-10 | -6.3037E-12 | 0 |
| 19 | 0 | 7.3591E-07 | 1.1835E-07 | 1.8792E-09 | -1.0374E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.201 | mm | 0.0568 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 26.827 | mm | 0.107 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.201 | mm | 0.0568 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.15 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.201 | mm | 0.0568 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.65 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
