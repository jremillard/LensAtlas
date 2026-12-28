# Zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.75 to 7.16

- lens: US8503093B2/example-1
- source: US8503093B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 19.37
- f_number: 2.75 to 7.16
- half_field_deg: 40.07 to 9.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 4.11 to
19.37 mm at f/2.75 to 7.16, with a half field of 40.07 to 9.53 degrees. The table gives 3 positions.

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
| 1 | 4.11 | 2.75 | 40.07 | 12.195 | 3.709 | 1.456 |
| 2 | 8.92 | 4.14 | 20.18 | 4.524 | 8.363 | 1.636 |
| 3 | 19.37 | 7.16 | 9.53 | 0.971 | 18.975 | 2.092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -53.7096 | 0.65 | 1.755 / 52.34 | element 1 |
| 2 | 4.5989 | 1.1 | air |  |
| 3 | 9.5753 | 2 | 1.6074 / 27 | element 2, asphere |
| 4 | 227.121 | d4 | air | asphere |
| 5 | infinity | -0.4 | air | stop |
| 6 | 4.7065 | 1.6 | 1.49589 / 82.24 | element 3, asphere |
| 7 | -9.3977 | 0.1 | air | conic |
| 8 | 4.4565 | 1.45 | 1.83481 / 42.73 | element 4 |
| 9 | 42.735 | 0.4 | 1.90366 / 31.27 | element 5 |
| 10 | 2.7198 | d10 | air |  |
| 11 | 200 | 1.7 | 1.53153 / 55.95 | element 6 |
| 12 | -8.303 | d12 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.4923 | -3.0012E-04 | -8.0514E-05 | 5.1207E-06 | -8.8966E-08 |
| 4 | 0 | -6.7682E-04 | -3.727E-05 | 2.114E-06 | 3.0494E-08 |
| 6 | -0.9605 | -1.0692E-04 | 0 | 0 | 0 |
| 7 | -5.5 | 0 | 0 | 0 | 0 |
| 12 | 0 | 7.6262E-04 | -3.1283E-05 | 9.2829E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.82 | mm | 0.0113 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.07 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.92 | mm | 0.0357 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.18 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.37 | mm | 0.0775 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.46 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.53 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
