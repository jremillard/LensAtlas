# Zoom lens, 7 elements, 5.36 to 25.24 mm, f/1.85 to 5.87

- lens: US10539785B2/example-1
- source: US10539785B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 25.24
- f_number: 1.85 to 5.87
- half_field_deg: 35.78 to 10.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 5 aspheric surfaces. The focal length is 5.36 to 25.24 mm
at f/1.85 to 5.87, with a half field of 35.78 to 10.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.36 | 1.85 | 35.78 | 18.3 | 1 | 3.71 | 3.06 |
| 2 | 15.23 | 4.26 | 16.98 | 1.94 | 2.63 | 15.93 | 2.9 |
| 3 | 25.24 | 5.87 | 10.44 | 1.51 | -0.1 | 28.15 | 2.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -126.177 | 0.85 | 1.85104 / 40.3 | element 1, asphere |
| 2 | 7.048 | 2.93 | air | asphere |
| 3 | 13.616 | 1.6 | 1.95906 / 17.5 | element 2 |
| 4 | 26.806 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 6.79 | 2.67 | 1.76753 / 49.3 | element 3, asphere |
| 7 | 18.546 | 0.21 | air | asphere |
| 8 | 6.754 | 1.65 | 1.48749 / 70.2 | element 4 |
| 9 | 13.961 | 0.51 | 1.85478 / 24.8 | element 5 |
| 10 | 4.278 | 0.91 | air |  |
| 11 | 6.751 | 1.77 | 1.6935 / 53.2 | element 6, asphere |
| 12 | 33.956 | 1.46 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 22.424 | 1.93 | 1.48749 / 70.2 | element 7 |
| 15 | -38.354 | d15 | air |  |
| 16 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.02625E-04 | 7.8701E-06 | -1.26746E-07 | 7.76461E-10 |
| 2 | 0 | -4.77965E-04 | 1.90614E-06 | 5.66789E-08 | -4.59701E-09 |
| 6 | 0 | -2.98216E-04 | -4.10038E-06 | -5.92404E-08 | 0 |
| 7 | 0 | -4.58162E-04 | 7.11715E-06 | -3.73866E-09 | 0 |
| 11 | 0 | -5.15595E-04 | 4.42038E-06 | 1.67647E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.78 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.23 | mm | 0.0609 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.63 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.98 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 25.24 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.44 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.31705), `ih_2` (calculated 4.54193): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 4.44305): printed BF 4.47 is the sum d15 + plate/n + 0.87;
  the paraxial focus at tele lies 0.027 mm from the printed image plane.
