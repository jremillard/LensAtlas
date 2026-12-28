# Zoom lens, 6 elements, 3.91 to 18.43 mm, f/2.85 to 7.25

- lens: US8503093B2/example-2
- source: US8503093B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.91 to 18.43
- f_number: 2.85 to 7.25
- half_field_deg: 42.24 to 9.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 3.91 to
18.43 mm at f/2.85 to 7.25, with a half field of 42.24 to 9.96 degrees. The table gives 3 positions.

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
| 1 | 3.91 | 2.85 | 42.24 | 11.785 | 3.307 | 1.512 |
| 2 | 8.49 | 4.24 | 21.04 | 4.318 | 7.786 | 1.557 |
| 3 | 18.43 | 7.25 | 9.96 | 0.879 | 17.646 | 1.657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300.1141 | 0.6 | 1.755 / 52.34 | element 1 |
| 2 | 4.6753 | 1.1 | air |  |
| 3 | 6.6199 | 1.85 | 1.6328 / 23.35 | element 2, asphere |
| 4 | 13.2374 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 7.0117 | 1.25 | 1.59201 / 67.05 | element 3, asphere |
| 7 | -12.9927 | 0.1 | air | conic |
| 8 | 3.5408 | 1.3 | 1.816 / 46.63 | element 4 |
| 9 | 14.2745 | 0.4 | 1.79504 / 28.69 | element 5 |
| 10 | 2.3832 | d10 | air |  |
| 11 | 1000 | 1.9 | 1.5311 / 55.91 | element 6 |
| 12 | -6.9659 | d12 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.9047 | -7.31917E-04 | -4.48631E-05 | 4.7592E-06 | -5.79203E-08 |
| 4 | 2.286 | -1.14753E-03 | -8.71361E-06 | 4.45605E-06 | -8.73198E-08 |
| 6 | -4.6643 | 9.48677E-04 | -2.49585E-05 | 0 | 0 |
| 7 | -2.3464 | 0 | 0 | 0 | 0 |
| 12 | -2.517 | 3.82584E-04 | -4.56444E-05 | 1.33199E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.91 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.88 | mm | 0.0115 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.24 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.49 | mm | 0.034 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.93 | mm | 0.0117 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.04 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.43 | mm | 0.0737 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.02 | mm | 0.0121 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.96 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
