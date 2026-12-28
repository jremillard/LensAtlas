# Zoom lens, 5 elements, 5.77 to 22.2 mm, f/2.91 to 6

- lens: US7764444B2/example-3
- source: US7764444B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.77 to 22.2
- f_number: 2.91 to 6
- half_field_deg: 38.25 to 9.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 5 elements and 4 aspheric surfaces. The focal length is 5.77 to
22.2 mm at f/2.91 to 6, with a half field of 38.25 to 9.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.77 | 2.91 | 38.25 | 18.52 | 1.8 | 6.32 |
| 2 | 11 | 3.81 | 19.65 | 7.05 | 1.77 | 10.62 |
| 3 | 22.2 | 6 | 9.885 | 1.5 | 19.36 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.824 | 0.7 | 1.83441 / 37.28 | element 1 |
| 2 | 5.491 | 1.41 | air | asphere |
| 3 | 11.526 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 1050.736 | d4 | air |  |
| 5 | infinity | -0.51 | air | stop |
| 6 | 4.676 | 4.65 | 1.53113 / 55.3 | element 3, asphere |
| 7 | -11.538 | 0.1 | air |  |
| 8 | -29.249 | 0.7 | 1.92286 / 20.88 | element 4 |
| 9 | 17.47 | 0.46 | air | asphere |
| 10 | infinity | d10 | air |  |
| 11 | -69.689 | 1.51 | 1.53113 / 55.3 | element 5 |
| 12 | -34.749 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.948 | -1.22782E-04 | 2.59208E-06 | -2.23252E-07 | 3.49305E-09 |
| 6 | -0.37 | 9.73136E-05 | 1.94831E-05 | -1.31372E-06 | 6.11195E-08 |
| 9 | 0 | 1.76178E-03 | 1.06045E-04 | -1.67422E-06 | 1.30027E-06 |
| 12 | 0 | 2.35677E-04 | -6.93308E-05 | 5.91438E-06 | -1.72314E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.77 | mm | 0.0231 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.93 | mm | 0.0317 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.25 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.23 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.61 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.67762): printed BF 4.61 equals the table spaces at tele;
  the paraxial focus of the rounded data is 4.678.
