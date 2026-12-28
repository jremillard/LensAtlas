# Zoom lens, 12 elements, 5.15 to 68.24 mm, f/3.51 to 5.9

- lens: US9470904B2/example-1
- source: US9470904B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 68.24
- f_number: 3.51 to 5.9
- half_field_deg: 37.65 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.15 to 68.24
mm at f/3.51 to 5.9, with a half field of 37.65 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.51 | 37.65 | 0.94 | 17.18 | 4.48 | 2.14 | 4.02 |
| 2 | 8.13 | 3.87 | 25.88 | 4 | 10.75 | 3.07 | 2.84 | 7.85 |
| 3 | 68.24 | 5.9 | 3.24 | 22.98 | 1.1 | 2.95 | 20.06 | 6.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.006 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 22.725 | 3.05 | 1.497 / 81.5 | element 2 |
| 3 | 171.041 | 0.2 | air |  |
| 4 | 26.796 | 2.15 | 1.6516 / 58.5 | element 3 |
| 5 | 133.556 | d5 | air |  |
| 6 | -94.893 | 0.5 | 1.883 / 40.8 | element 4 |
| 7 | 6.395 | 2.55 | air |  |
| 8 | -13.387 | 0.5 | 1.7725 / 49.6 | element 5 |
| 9 | 45.843 | 0.2 | air |  |
| 10 | 15.96 | 1.45 | 1.94595 / 18 | element 6 |
| 11 | -186.347 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 6.314 | 1.95 | 1.59201 / 67 | element 7, asphere |
| 14 | -28.862 | 1 | air | asphere |
| 15 | 10.979 | 0.46 | 1.84666 / 23.8 | element 8 |
| 16 | 5.831 | 0.85 | air |  |
| 17 | -14.14 | 1.5 | 1.48749 / 70.2 | element 9 |
| 18 | -7.079 | d18 | air |  |
| 19 | -29.363 | 0.45 | 1.7725 / 49.6 | element 10 |
| 20 | 411.426 | d20 | air |  |
| 21 | 12.864 | 2.6 | 1.51633 / 64.1 | element 11 |
| 22 | -29.582 | 0.45 | 1.76182 / 26.5 | element 12 |
| 23 | -73.269 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.27123E-04 | 6.78754E-06 | -2.91559E-07 |
| 14 | 0 | 5.72509E-04 | 1.00441E-05 | -4.50912E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.88 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.65 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.13 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.71 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.88 deg, position 2 | 3.68 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 68.24 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
