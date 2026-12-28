# Zoom lens, 7 elements, 6.14 to 23.55 mm, f/2.06 to 5.17

- lens: US8736973B2/example-7
- source: US8736973B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.14 to 23.55
- f_number: 2.06 to 5.17
- half_field_deg: 33.55 to 11.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 6 aspheric surfaces. The focal length is 6.14 to 23.55 mm at
f/2.06 to 5.17, with a half field of 33.55 to 11.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.14 | 2.06 | 33.55 | 18.8 | 2.24 | 4.53 |
| 2 | 14.83 | 3.61 | 17.32 | 4.9 | 12.22 | 4.49 |
| 3 | 23.55 | 5.17 | 11.11 | 1.27 | 22.19 | 4.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7238.032 | 1.3 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 7.004 | 2.38 | air | asphere |
| 3 | 12.664 | 2.05 | 1.92286 / 18.9 | element 2 |
| 4 | 28.452 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.2 | air |  |
| 7 | 7.272 | 2.7 | 1.76414 / 49 | element 3, asphere |
| 8 | 307.763 | 0.2 | air | asphere |
| 9 | 8.423 | 1.6 | 1.883 / 40.8 | element 4 |
| 10 | 8.552 | 0.4 | 2.14352 / 17.8 | element 5 |
| 11 | 4.75 | 3.15 | air |  |
| 12 | 20.559 | 1.6 | 1.883 / 40.8 | element 6, asphere |
| 13 | 405.354 | 0.6 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 20.352 | 1.8 | 1.60311 / 60.6 | element 7 |
| 16 | 3086.124 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -4.49743E-05 | 1.06216E-06 | -2.61882E-09 | -3.48695E-11 |
| 2 | -2.58403 | 6.32275E-04 | -7.76044E-06 | 1.78744E-07 | -1.6028E-09 |
| 7 | -0.367173 | -1.15919E-04 | -5.75992E-07 | -1.82951E-08 | -3.70363E-10 |
| 8 | 867.739 | 4.71782E-06 | 8.54371E-07 | -1.48366E-08 | -8.11189E-10 |
| 12 | 0.629157 | 1.10227E-05 | 2.12241E-06 | -5.60447E-07 | 5.27399E-08 |
| 13 | 453.415 | 1.54792E-05 | 3.90558E-07 | -6.51412E-07 | 5.9784E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.14 | mm | 0.0246 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.72 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.55 deg, position 1 | 4.07 | mm | 0.0814 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14.83 | mm | 0.0593 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.72 | mm | 0.00742 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.32 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.55 | mm | 0.0942 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.72 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.11 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.66911), `ih_2` (calculated 4.52769): the printed height
  is that without distortion.
- **Doubtful values** `bf_2` (calculated 0.729789), `bf_3` (calculated 0.745474): BF is the table's
  last distance (same at all positions); the paraxial focus from the rounded data and variable
  spaces differs slightly.
