# Zoom lens, 7 elements, 5.36 to 25.21 mm, f/2.06 to 6.1

- lens: US9628714B2/embodiment-6
- source: US9628714B2
- example: Numerical Embodiment 6, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 25.21
- f_number: 2.06 to 6.1
- half_field_deg: 36.61 to 8.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup apparatus
including the same". It has 7 elements and 5 aspheric surfaces. The focal length is 5.36 to 25.21 mm
at f/2.06 to 6.1, with a half field of 36.61 to 8.97 degrees. The table gives 3 positions.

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
| 1 | 5.36 | 2.06 | 36.61 | 18.78 | 0.3 | 4.51 |
| 2 | 15.28 | 5 | 14.6 | 4.29 | 0.05 | 16.73 |
| 3 | 25.21 | 6.1 | 8.97 | 1.41 | -0.2 | 28.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10240.325 | 0.9 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.228 | 2.99 | air | asphere |
| 3 | 13.714 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 34.779 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 7.354 | 2.5 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 328.278 | 0.2 | air | asphere |
| 8 | 5.806 | 1.86 | 1.4586 / 90.2 | element 4 |
| 9 | 27.018 | 1.01 | 2.0033 / 28.3 | element 5 |
| 10 | 3.939 | 1.03 | air |  |
| 11 | 11.099 | 1.7 | 1.6935 / 53.2 | element 6 |
| 12 | -30.369 | d12 | air | asphere |
| 13 | 19.685 | 1.7 | 1.6968 / 55.5 | element 7 |
| 14 | -1559.414 | 3.55 | air |  |
| 15 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.6888E-04 | 3.88233E-06 | -4.33771E-08 | 1.8277E-10 |
| 2 | -2.03052 | 4.27922E-04 | -4.17442E-06 | 1.23794E-07 | -1.62488E-09 |
| 6 | -0.408747 | -4.73185E-05 | -1.46451E-06 | 0 | 0 |
| 7 | 406.53 | 1.60052E-05 | -1.50489E-07 | 0 | 0 |
| 12 | 89.9077 | -1.37437E-04 | -1.36274E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.61 deg, position 1 | 3.98 | mm | 0.0796 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.28 | mm | 0.0611 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.6 deg, position 2 | 3.98 | mm | 0.0796 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 25.21 | mm | 0.101 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.97 deg, position 3 | 3.98 | mm | 0.0796 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.50738): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.402675): printed BF 0.50 equals the last spacing (lengths
  are consistent), but the paraxial focus at tele with these rounded data falls at 0.403.
