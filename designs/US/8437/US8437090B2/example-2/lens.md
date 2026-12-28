# Zoom lens, 12 elements, 5.13 to 68.26 mm, f/3.55 to 6.09

- lens: US8437090B2/example-2
- source: US8437090B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 68.26
- f_number: 3.55 to 6.09
- half_field_deg: 37.53 to 3.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.13 to 68.26
mm at f/3.55 to 6.09, with a half field of 37.53 to 3.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.55 | 37.53 | 0.97 | 16.79 | 1.9 | 5.93 | 4.28 |
| 2 | 14.29 | 4.56 | 15.37 | 8.78 | 5.54 | 2.05 | 6.98 | 11.92 |
| 3 | 68.26 | 6.09 | 3.21 | 24.55 | 0.52 | 4.62 | 16.94 | 7.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.105 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.149 | 2.5 | 1.497 / 81.5 | element 2 |
| 3 | -896.593 | 0.2 | air |  |
| 4 | 29.174 | 1.95 | 1.6968 / 55.5 | element 3 |
| 5 | 133.477 | d5 | air |  |
| 6 | -107.677 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.781 | 2.23 | air | asphere |
| 8 | -25.388 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 19.958 | 0.2 | air |  |
| 10 | 10.787 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 48.53 | d11 | air |  |
| 12 | 8.02 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -43.077 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 14.032 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.726 | 0.37 | air |  |
| 17 | 28.459 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -11.506 | d18 | air |  |
| 19 | -21.561 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 34.086 | d20 | air |  |
| 21 | 16.262 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -35.941 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | -616.53 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.09648 | 7.01327E-04 | 1.67084E-05 | -4.05009E-07 | 2.3046E-08 |
| 12 | -1.13386 | 5.16885E-05 | -3.63367E-06 | 3.63312E-06 | -1.6754E-07 |
| 13 | -142.198 | -3.07739E-05 | 8.68663E-06 | 2.96062E-06 | -1.33285E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.21 | mm | 0.0208 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.53 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.29 | mm | 0.0572 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.85 | mm | 0.0514 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.37 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.26 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.17 | mm | 0.0341 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.21 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
