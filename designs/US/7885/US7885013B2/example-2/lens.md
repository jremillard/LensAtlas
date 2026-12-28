# Zoom lens, 9 elements, 5.09 to 49.13 mm, f/3.22 to 6

- lens: US7885013B2/example-2
- source: US7885013B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.09 to 49.13
- f_number: 3.22 to 6
- half_field_deg: 40.58 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.09 to 49.13 mm at
f/3.22 to 6, with a half field of 40.58 to 4.5 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.22 | 40.58 | 0.18 | 15.93 | 2.63 | 4.02 |
| 2 | 8.86 | 4.13 | 23.565 | 3.38 | 11.89 | 7.72 | 3.52 |
| 3 | 15.82 | 4.89 | 13.455 | 8.35 | 8.46 | 11.35 | 3.76 |
| 4 | 28.26 | 5.54 | 7.705 | 12.85 | 5.56 | 14.54 | 3.52 |
| 5 | 49.13 | 6 | 4.495 | 16.11 | 1.74 | 16.42 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.75 | 0.8 | 2.10225 / 16.79 | element 1 |
| 2 | 19.118 | 3.62 | 1.76802 / 49.24 | element 2 |
| 3 | -178.118 | d3 | air | asphere |
| 4 | -285.349 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.941 | 2.47 | air | asphere |
| 6 | -267.977 | 1.78 | 2.10225 / 16.79 | element 4 |
| 7 | -18.223 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 40.283 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.411 | 2.57 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -22.837 | 0.02 | air | asphere |
| 12 | 5.448 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 34.274 | 0.62 | 2.0033 / 28.27 | element 8 |
| 14 | 3.582 | d14 | air |  |
| 15 | 36.56 | 3.31 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -14.197 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.60141E-06 | -6.14494E-10 | -1.66413E-10 | 9.968E-13 |
| 4 | 9.661 | -6.41121E-05 | -3.7513E-07 | 3.89598E-08 | -3.76958E-10 |
| 5 | 0.42 | -2.06875E-05 | 4.78893E-06 | -5.64122E-07 | 1.10339E-08 |
| 8 | -1.493 | -3.76904E-04 | 7.91618E-07 | 1.71181E-08 | -5.12772E-09 |
| 10 | 0.971 | -1.16819E-03 | -2.45336E-05 | -3.08002E-06 | 2.76241E-08 |
| 11 | -4.177 | 6.64728E-04 | 3.58772E-05 | -4.27344E-06 | 6.89037E-07 |
| 15 | 0 | 4.94926E-05 | -3.22056E-06 | 0 | 0 |
| 16 | 0 | 1.33322E-04 | -5.96091E-06 | 5.14652E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.48 | mm | 0.0219 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.58 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.86 | mm | 0.0354 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.97 | mm | 0.0199 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.565 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.82 | mm | 0.0633 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.21 | mm | 0.0208 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.455 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 28.26 | mm | 0.113 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.97 | mm | 0.0199 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.705 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 49.13 | mm | 0.197 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.65 | mm | 0.0246 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.495 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 4.99363), `bf_3` (calculated 5.24936), `bf_4` (calculated
  5.01761), `bf_5` (calculated 4.71306): printed BF differs from the paraxial focus of the printed
  spaces by up to 0.07 mm (printed BF equals the sum of the image-side spaces, lens file matches the
  table).
