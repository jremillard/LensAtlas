# Zoom lens, 7 elements, 5.36 to 25.24 mm, f/1.8 to 6.08

- lens: US8421904B2/example-4
- source: US8421904B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 25.24
- f_number: 1.8 to 6.08
- half_field_deg: 36.6 to 10.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens apparatus and image pickup apparatus".
It has 7 elements and 5 aspheric surfaces. The focal length is 5.36 to 25.24 mm at f/1.8 to 6.08,
with a half field of 36.6 to 10.39 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.36 | 1.8 | 36.6 | 16.13 | 4 | 4.57 |
| 2 | 15.3 | 5 | 16.83 | 2.82 | 1.9 | 16.66 |
| 3 | 25.24 | 6.08 | 10.39 | 1.65 | -0.2 | 28.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.9 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.466 | 3.05 | air | asphere |
| 3 | 13.812 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 32.567 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 7.326 | 2.5 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 12926.791 | 0.2 | air | asphere |
| 8 | 5.59 | 2.05 | 1.4586 / 90.2 | element 4 |
| 9 | 23.95 | 0.5 | 2.0033 / 28.3 | element 5 |
| 10 | 4.043 | 1.25 | air |  |
| 11 | 12.841 | 1.7 | 1.6935 / 53.2 | element 6 |
| 12 | -41.318 | d12 | air | asphere |
| 13 | 21.428 | 1.7 | 1.6968 / 55.5 | element 7 |
| 14 | -291.759 | 3.55 | air |  |
| 15 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.57884E-04 | 3.9999E-06 | -4.60508E-08 | 1.91636E-10 |
| 2 | -2.11313 | 4.29499E-04 | -3.53813E-06 | 1.22486E-07 | -1.73905E-09 |
| 6 | -0.29294 | -5.0072E-05 | -2.0923E-06 | 0 | 0 |
| 7 | 8112820 | 6.57682E-05 | -9.86821E-07 | 0 | 0 |
| 12 | 154.107 | -6.97739E-05 | -1.03987E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.6 deg, position 1 | 3.98 | mm | 0.0796 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.3 | mm | 0.0612 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.83 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 25.24 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.39 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.50359): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.412757): printed back focus 0.50 is the fixed last space;
  the rounded table focuses at 0.41 at tele.
