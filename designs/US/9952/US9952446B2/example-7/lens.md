# Zoom lens, 14 elements, 17.44 to 86.29 mm, f/1.85 to 2.47

- lens: US9952446B2/example-7
- source: US9952446B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.44 to 86.29
- f_number: 1.85 to 2.47
- half_field_deg: 9.76 to 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 17.44 to 86.29
mm at f/1.85 to 2.47, with a half field of 9.76 to 1.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 17.44 | 1.85 | 9.76 | 2.19 | 13.45 | 2.74 | 4.23 |
| 2 | 58.1 | 2.22 | 2.96 | 11.77 | 3.87 | 5.48 | 1.5 |
| 3 | 86.29 | 2.47 | 1.99 | 14.16 | 1.48 | 0.99 | 5.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.621 | 5.5 | 1.48749 / 70.2 | element 1 |
| 2 | -262.608 | 0.15 | air |  |
| 3 | 26.993 | 5 | 1.497 / 81.5 | element 2 |
| 4 | 73.966 | 10.15 | air |  |
| 5 | 25.972 | 4 | 1.48749 / 70.2 | element 3 |
| 6 | -237.764 | 1.2 | 1.85478 / 24.8 | element 4 |
| 7 | 27.643 | d7 | air |  |
| 8 | 54.786 | 0.7 | 2.001 / 29.1 | element 5 |
| 9 | 9.218 | 3.05 | air |  |
| 10 | -9.185 | 0.7 | 1.7725 / 49.6 | element 6 |
| 11 | 18.217 | 1.6 | 1.95906 / 17.5 | element 7 |
| 12 | -37.555 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 12.404 | 3.4 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -33.298 | 0.15 | air | asphere |
| 16 | 10.31 | 2.8 | 1.48749 / 70.2 | element 9 |
| 17 | 149.183 | 0.8 | 2.00069 / 25.5 | element 10 |
| 18 | 8.616 | 1.65 | air |  |
| 19 | 15.457 | 2.4 | 1.6516 / 58.5 | element 11 |
| 20 | -29.305 | d20 | air |  |
| 21 | 45.802 | 2.4 | 1.85478 / 24.8 | element 12 |
| 22 | -10.686 | 0.6 | 1.91082 / 35.3 | element 13 |
| 23 | 12.831 | d23 | air |  |
| 24 | 11.784 | 2 | 1.804 / 46.6 | element 14 |
| 25 | 491.9 | 2.02 | air |  |
| 26 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 27 | infinity | 3.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0.0648237 | -4.87956E-05 | 4.98814E-08 | -1.98583E-10 |
| 15 | 0 | 8.28321E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.44 | mm | 0.0698 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.84 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.76 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 58.1 | mm | 0.232 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.84 | mm | 0.0291 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.96 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 86.29 | mm | 0.345 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0431 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.99 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
