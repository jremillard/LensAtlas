# Zoom lens, 11 elements, 15.62 to 42.97 mm, f/2.5 to 3.15

- lens: US9678408B2/example-3
- source: US9678408B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.62 to 42.97
- f_number: 2.5 to 3.15
- half_field_deg: 35.65 to 17.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 15.62 to 42.97
mm at f/2.5 to 3.15, with a half field of 35.65 to 17.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d7 | d12 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.62 | 2.5 | 35.65 | 23.87 | 5.69 | 7.91 | 0.77 | 13.12 | 3 |
| 2 | 28.71 | 2.88 | 24.78 | 0.9 | 5.98 | 6.38 | 2.32 | 5.1 | 19.72 |
| 3 | 42.97 | 3.15 | 17.63 | 0.83 | 0.09 | 3.87 | 4.69 | 16.31 | 16.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.173 | 1.73 | 1.71166 / 48.2 | element 1, asphere |
| 2 | 16.453 | 4.76 | air |  |
| 3 | -90.329 | 0.99 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 57.235 | 0.38 | air |  |
| 5 | 35.708 | 1.69 | 1.94595 / 18 | element 3 |
| 6 | 113.336 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 21.957 | 3.01 | 1.83614 / 42.5 | element 4, asphere |
| 9 | -231.87 | 1.32 | air |  |
| 10 | 19.661 | 3.48 | 1.83586 / 42.7 | element 5 |
| 11 | -86.236 | 1.4 | 1.85478 / 24.8 | element 6 |
| 12 | 12.5 | d12 | air |  |
| 13 | 16.786 | 0.68 | 1.83781 / 39.2 | element 7 |
| 14 | 9.994 | 5.45 | 1.73277 / 53.8 | element 8 |
| 15 | -33.504 | d15 | air |  |
| 16 | -32.117 | 2.03 | 1.84653 / 23.8 | element 9 |
| 17 | -13.459 | 0.58 | 1.83629 / 40.8 | element 10 |
| 18 | 26.978 | d18 | air | asphere |
| 19 | 49.908 | 3.15 | 1.497 / 81.5 | element 11 |
| 20 | -60.395 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.98556E-06 | -1.67674E-08 | 2.77032E-10 | -5.91334E-13 |
| 3 | 0 | 7.53013E-07 | -1.77568E-08 | -2.20841E-10 | -2.23602E-13 |
| 8 | 0 | -9.98361E-06 | -3.47467E-08 | 2.21342E-10 | -1.24169E-12 |
| 18 | 0 | 5.35227E-05 | 9.26754E-08 | -1.21473E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.62 | mm | 0.0625 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.65 deg, position 1 | 11.2 | mm | 0.224 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.71 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.72 | mm | 0.0789 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.78 deg, position 2 | 13.25 | mm | 0.265 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 42.97 | mm | 0.172 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.57 | mm | 0.0663 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.63 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 9.61397), `ih_2` (calculated 12.7603): the printed height
  is that without distortion.
