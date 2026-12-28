# Zoom lens, 8 elements, 4.64 to 10.299 mm, f/2.07 to 2.65

- lens: US8446520B2/embodiment-1
- source: US8446520B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 10.299
- f_number: 2.07 to 2.65
- half_field_deg: 49.71 to 24.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 7 aspheric surfaces. The focal length is 4.64 to 10.299 mm at f/2.07 to 2.65,
with a half field of 49.71 to 24.79 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6402 | 2.07 | 49.7098 | 23.6313 | 2.1787 | 5.0864 | 2.55 | 0.881479 |
| 2 | 6.9137 | 2.29 | 35.0496 | 11.9638 | 2.1453 | 6.4956 | 3.4626 | 0.886723 |
| 3 | 10.2992 | 2.65 | 24.7918 | 4.2975 | 1.5345 | 8.6386 | 4.9381 | 0.873306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.466 | 2.016 | 1.68966 / 53 | element 1, asphere |
| 2 | 5.489 | 5.034 | air | asphere |
| 3 | 16.023 | 2.2 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 23.3 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 10.055 | 1.398 | 1.8047 / 41 | element 3, asphere |
| 7 | 49.693 | 0.933 | air |  |
| 8 | 22.053 | 1.35 | 1.835 / 43 | element 4 |
| 9 | -140.139 | 0.4 | 1.80518 / 25.5 | element 5 |
| 10 | 8.94 | d10 | air |  |
| 11 | 8.193 | 2.5 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -22.844 | 0.3 | air |  |
| 13 | 14.147 | 0.7 | 1.72825 / 28.3 | element 7 |
| 14 | 6.219 | d14 | air |  |
| 15 | 9.937 | 1.922 | 1.51443 / 63.3 | element 8, asphere |
| 16 | 40.882 | d16 | air | asphere |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.15959E-04 | 1.46087E-07 | 2.55385E-10 | 0 |
| 2 | -0.894415 | 1.56211E-04 | -8.50454E-07 | -6.9238E-08 | 5.41652E-10 |
| 3 | -1.15758 | 9.48348E-05 | -1.26303E-07 | -2.58189E-09 | 0 |
| 6 | -0.575419 | -1.53947E-06 | -4.49953E-07 | -3.3449E-08 | 9.5512E-10 |
| 11 | 0 | -3.56486E-04 | -5.33043E-07 | -3.91783E-08 | 0 |
| 15 | 1.37651 | -2.07124E-04 | -1.43147E-05 | 2.83699E-07 | -7.5017E-09 |
| 16 | 0 | 9.63145E-05 | -1.13976E-05 | 9.43475E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6402 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88151 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.7098 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 6.9137 | mm | 0.0277 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88677 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 35.0496 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 10.2992 | mm | 0.0412 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88337 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.7918 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 0.873306): printed BF 0.88337 differs by 0.01 from the
  paraxial focus of the rounded table.
