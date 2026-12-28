# Zoom lens, 12 elements, 17.84 to 85.85 mm, f/1.85 to 2.47

- lens: US9952446B2/example-3
- source: US9952446B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.84 to 85.85
- f_number: 1.85 to 2.47
- half_field_deg: 9.55 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 17.84 to 85.85
mm at f/1.85 to 2.47, with a half field of 9.55 to 2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 17.84 | 1.85 | 9.55 | 2.39 | 20.41 | 4.8 | 6.15 |
| 2 | 45.88 | 2.09 | 3.74 | 14.89 | 7.91 | 7.41 | 3.54 |
| 3 | 85.85 | 2.47 | 2 | 21.32 | 1.48 | 1.57 | 9.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.672 | 3.6 | 1.48749 / 70.2 | element 1 |
| 2 | -220.569 | 0.15 | air |  |
| 3 | 40.056 | 4.2 | 1.497 / 81.5 | element 2 |
| 4 | 178.292 | 0.15 | air |  |
| 5 | 24.838 | 4.5 | 1.497 / 81.5 | element 3 |
| 6 | 59.639 | 9.32 | air |  |
| 7 | 62.096 | 1 | 1.85478 / 24.8 | element 4 |
| 8 | 20.292 | d8 | air |  |
| 9 | 192.113 | 0.5 | 1.91082 / 35.3 | element 5 |
| 10 | 10.909 | 2.2 | air |  |
| 11 | -12.423 | 0.5 | 1.7725 / 49.6 | element 6 |
| 12 | -87.81 | 1.51 | air |  |
| 13 | 70.846 | 1.2 | 1.95906 / 17.5 | element 7 |
| 14 | -42.199 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 12.245 | 3.5 | 1.6935 / 53.2 | element 8, asphere |
| 17 | -63.237 | 2.63 | air | asphere |
| 18 | 18.596 | 0.6 | 1.85478 / 24.8 | element 9 |
| 19 | 6.947 | 3.7 | 1.48749 / 70.2 | element 10 |
| 20 | -150.996 | d20 | air |  |
| 21 | -85.804 | 0.5 | 1.48749 / 70.2 | element 11 |
| 22 | 14.16 | d22 | air |  |
| 23 | 15.445 | 2 | 2.001 / 29.1 | element 12 |
| 24 | 259.601 | 2 | air |  |
| 25 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 26 | infinity | 2.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0.0636561 | -4.58066E-05 | -6.41225E-08 | -1.02282E-09 |
| 17 | 0 | 4.78853E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.84 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.35 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.55 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 45.88 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.35 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.74 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 85.85 | mm | 0.343 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.35 | mm | 0.0429 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
