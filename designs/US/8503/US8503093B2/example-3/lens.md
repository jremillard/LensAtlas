# Zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.78 to 7.27

- lens: US8503093B2/example-3
- source: US8503093B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 19.37
- f_number: 2.78 to 7.27
- half_field_deg: 39.12 to 9.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 4.11 to
19.37 mm at f/2.78 to 7.27, with a half field of 39.12 to 9.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.11 | 2.78 | 39.12 | 12.279 | 3.943 | 1.447 |
| 2 | 8.92 | 4.19 | 20.26 | 4.775 | 8.705 | 1.628 |
| 3 | 19.37 | 7.27 | 9.53 | 1.295 | 19.542 | 2.109 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.0251 | 0.7 | 1.755 / 52.34 | element 1 |
| 2 | 4.567 | 1.1 | air |  |
| 3 | 9.5432 | 1.9 | 1.6074 / 27 | element 2, asphere |
| 4 | 139.553 | d4 | air | asphere |
| 5 | infinity | -0.4 | air | stop |
| 6 | 4.5356 | 1.45 | 1.49589 / 82.24 | element 3, asphere |
| 7 | -9.4539 | 0.1 | air | conic |
| 8 | 4.5045 | 1.4 | 1.83481 / 42.73 | element 4 |
| 9 | 20.7499 | 0.4 | 1.90366 / 31.27 | element 5 |
| 10 | 2.7081 | d10 | air |  |
| 11 | 1000 | 1.7 | 1.53153 / 55.95 | element 6 |
| 12 | -8.3201 | d12 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.7302 | -4.55676E-04 | -8.70426E-05 | 5.22458E-06 | -1.40954E-07 |
| 4 | 0 | -7.90538E-04 | -4.08518E-05 | 2.11308E-06 | 8.73038E-09 |
| 6 | -0.9952 | -8.48165E-05 | 0 | 0 | 0 |
| 7 | -5.6337 | 0 | 0 | 0 | 0 |
| 12 | 0 | 7.94093E-04 | -3.86107E-05 | 1.29274E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.12 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.92 | mm | 0.0357 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.26 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.37 | mm | 0.0775 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.48 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.53 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
