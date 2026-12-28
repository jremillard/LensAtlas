# Zoom lens, 6 elements, 3.63 to 15.4 mm, f/2.79 to 6.88

- lens: US8503093B2/example-7
- source: US8503093B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.63 to 15.4
- f_number: 2.79 to 6.88
- half_field_deg: 43.28 to 11.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 3.63 to
15.4 mm at f/2.79 to 6.88, with a half field of 43.28 to 11.92 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.63 | 2.79 | 43.28 | 9.136 | 2.991 | 0.764726 |
| 2 | 7.48 | 4.12 | 23.85 | 3.354 | 6.974 | 0.769358 |
| 3 | 15.4 | 6.88 | 11.92 | 0.547 | 15.179 | 0.786095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.8377 | 0.7 | 1.741 / 52.7 | element 1 |
| 2 | 3.978 | 1.3 | air |  |
| 3 | 11.999 | 1.65 | 1.632 / 23.4 | element 2, asphere |
| 4 | -281.3669 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.3972 | 1.25 | 1.59201 / 67.1 | element 3, asphere |
| 7 | -9.5474 | 0.1 | air | conic |
| 8 | 4 | 1.25 | 1.7725 / 49.6 | element 4 |
| 9 | 77.2082 | 0.4 | 1.90366 / 31.3 | element 5 |
| 10 | 2.3927 | d10 | air |  |
| 11 | 20.6616 | 1.6 | 1.5311 / 56 | element 6 |
| 12 | -10.2673 | 1.247 | air | asphere |
| 13 | infinity | 0.71 | 1.5168 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.645 | 8.6211E-05 | -2.1308E-04 | 2.6762E-05 | -1.2594E-07 |
| 4 | 0 | -9.2497E-04 | -2.0163E-04 | 3.0631E-05 | -8.6828E-07 |
| 6 | 1.043 | -3.023E-03 | -1.8165E-04 | -9.9188E-06 | 0 |
| 7 | -7 | 0 | 0 | 0 | 0 |
| 12 | 0 | 9.2424E-04 | -6.6053E-05 | 1.9619E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.63 | mm | 0.0145 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.28 deg, position 1 | 2.85 | mm | 0.057 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.48 | mm | 0.0299 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.85 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 15.4 | mm | 0.0616 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.92 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
