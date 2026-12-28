# Zoom lens, 12 elements, 5.08 to 17.8 mm, f/3.51 to 4.85

- lens: US8270090B2/example-4
- source: US8270090B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 17.8
- f_number: 3.51 to 4.85
- half_field_deg: 40.16 to 11.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 5 aspheric surfaces. The focal length is 5.08 to 17.8 mm at
f/3.51 to 4.85, with a half field of 40.16 to 11.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.51 | 40.16 | 0.5 | 11.39 | 5.42 | 1.51 |
| 2 | 9.4 | 4.4 | 22.205 | 6.81 | 5.08 | 3.87 | 3.06 |
| 3 | 17.8 | 4.85 | 11.855 | 11.39 | 0.5 | 2.05 | 4.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.959 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 10.026 | 2.01 | air |  |
| 3 | infinity | 8.2 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 15.9 | 2.87 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -19.059 | 0.5 | 1.92286 / 20.88 | element 3 |
| 7 | -19.884 | d7 | air | asphere |
| 8 | 43.853 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.265 | 1.25 | air |  |
| 10 | -17.823 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 8.797 | 1.04 | 1.92286 / 20.88 | element 6 |
| 12 | 3459.522 | d12 | air |  |
| 13 | 7.423 | 1.54 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -1923.137 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 7.762 | 2.21 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -8.733 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -16.05 | d18 | air |  |
| 19 | -16.149 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.429 | 3.06 | 1.497 / 81.54 | element 11 |
| 21 | 47.507 | 1.08 | air |  |
| 22 | 15.496 | 1.84 | 1.84666 / 23.78 | element 12 |
| 23 | -90.773 | 2.97 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.92898E-06 | -1.51793E-06 | -1.45428E-08 | 1.07679E-09 |
| 7 | 0 | 4.70669E-05 | -1.85915E-06 | 1.3445E-08 | 6.20817E-10 |
| 13 | 0 | -1.08744E-04 | -1.2544E-05 | 4.35562E-06 | -1.76051E-07 |
| 14 | 0 | 2.15233E-04 | -2.32177E-05 | 7.37206E-06 | -3.48784E-07 |
| 16 | 0 | -3.51981E-04 | -3.85528E-05 | 5.38642E-06 | -3.09463E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.16 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.8 | mm | 0.0712 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
