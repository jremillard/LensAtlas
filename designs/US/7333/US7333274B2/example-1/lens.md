# Zoom lens, 9 elements, 5.967 to 17.687 mm, f/1.84 to 2.27

- lens: US7333274B2/example-1
- source: US7333274B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.967 to 17.687
- f_number: 1.84 to 2.27
- half_field_deg: 38.21 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image taking apparatus equipped with a zoom
lens system". It has 9 elements and 4 aspheric surfaces. The focal length is 5.967 to 17.687 mm at
f/1.84 to 2.27, with a half field of 38.21 to 14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.967 | 1.84 | 38.21 | 1 | 15.23 | 3.79 | 4.7 |
| 2 | 10.171 | 2.04 | 23.89 | 7.66 | 6.57 | 4.38 | 6.86 |
| 3 | 17.687 | 2.27 | 14 | 15.98 | 1.5 | 8.22 | 8.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.826 | 4.58 | 1.51633 / 64.14 | element 1 |
| 2 | 112.202 | d2 | air |  |
| 3 | 28.599 | 1.4 | 1.883 / 40.76 | element 2 |
| 4 | 8.027 | 2.96 | air |  |
| 5 | 45.69 | 1.2 | 1.834 / 37.16 | element 3 |
| 6 | 11.957 | 1.95 | air |  |
| 7 | -40.545 | 1.3 | 1.834 / 37.16 | element 4 |
| 8 | 77.198 | 0.8 | air |  |
| 9 | 21.082 | 2.5 | 1.92286 / 20.88 | element 5 |
| 10 | -202.956 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 13.634 | 3 | 1.7433 / 49.33 | element 6, asphere |
| 13 | -34.94 | 0.3 | air | asphere |
| 14 | 9.995 | 3.5 | 1.497 / 81.54 | element 7 |
| 15 | -16.522 | 0.32 | air |  |
| 16 | -78.441 | 0.86 | 1.84666 / 23.78 | element 8 |
| 17 | 6.416 | d17 | air |  |
| 18 | 15.271 | 3 | 1.8061 / 40.92 | element 9, asphere |
| 19 | -52.723 | d19 | air | asphere |
| 20 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.175 | -1.5177E-04 | -1.22059E-06 | -6.0057E-08 | 0 |
| 13 | -1.273 | 2.22054E-05 | -1.32154E-06 | -1.69221E-08 | 0 |
| 18 | -1.323 | 6.11593E-05 | 2.76946E-06 | -4.80254E-09 | 1.01832E-10 |
| 19 | -50 | 5.57112E-05 | 3.38998E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.967 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.171 | mm | 0.0407 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.687 | mm | 0.0707 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
