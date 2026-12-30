# Zoom lens, 8 elements, 24.71 to 48.52 mm, f/4.64 to 6.49

- lens: US12517333B2/example-3
- source: US12517333B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 48.52
- f_number: 4.64 to 6.49
- half_field_deg: 36.1 to 23.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 24.71 to 48.52 mm at
f/4.64 to 6.49, with a half field of 36.1 to 23.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 24.71 | 4.64 | 36.1 | 34.02 | 14.34 | 7.48 | 16.96 |
| 2 | 36.32 | 5.88 | 28.72 | 12.88 | 17.31 | 4.5 | 26.97 |
| 3 | 48.52 | 6.49 | 23.02 | 1.01 | 17.82 | 3.99 | 36.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.845 | 1.4 | 1.62299 / 58.2 | element 1 |
| 2 | 19.941 | 7.96 | air |  |
| 3 | 111.062 | 3.3 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 51.12 | 0.15 | air |  |
| 5 | 27.285 | 3.28 | 1.85026 / 32.3 | element 3 |
| 6 | 42.225 | d6 | air |  |
| 7 | 21.725 | 3.96 | 1.95375 / 32.3 | element 4 |
| 8 | 1131.357 | 2.85 | air |  |
| 9 | -46.823 | 0.55 | 1.8081 / 22.8 | element 5 |
| 10 | 20.233 | 0.51 | air |  |
| 11 | 60.58 | 1.7 | 1.804 / 46.5 | element 6 |
| 12 | -36.758 | 1.68 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 5.2 | air |  |
| 15 | -49.571 | 2.22 | 1.497 / 81.5 | element 7 |
| 16 | -27.201 | d16 | air |  |
| 17 | 39.782 | 3.43 | 1.5311 / 55.9 | element 8, asphere |
| 18 | 50.673 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.84216E-06 | 8.01311E-10 | 5.12283E-11 | -2.30863E-13 | 5.59343E-16 |
| 17 | 0 | -4.3685E-05 | -1.04709E-07 | 1.10943E-09 | -6.81115E-12 | 1.19305E-14 |
| 18 | 0 | -4.39901E-05 | -9.00326E-08 | 9.46107E-10 | -5.2884E-12 | 9.00245E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.96 | mm | 0.0678 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 18.02 | mm | 0.36 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 36.32 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.97 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.72 deg, position 2 | 19.9 | mm | 0.398 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.52 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.98 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.02 deg, position 3 | 20.62 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 22.8003), `ih_3` (calculated 23.7506): the printed height
  is that without distortion.
- **Corrected misprint:** the aspheric term A6 of surface 18 is -9.00326E-08, not 9.00326E-08; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 7.6, 7.6, 10, 39; at position 2 3.8, 5.1, 8.3, 21; at position 3
  2.3, 5.5, 8.2, 20 micrometers (rms radius); with the printed value they are 7.6, 45, 172, 809;
  3.8, 113, 416, 2167; 3.6, 176, 611, 3024. No other single wrong digit, sign or power of ten in the
  table does as well, and the printed focal lengths don't depend on this value. With it the
  distortion is also like that of the other five examples: the image heights come out 13, 7 and 5 %
  smaller than printed in all of them, with the printed value 0.5 % smaller, 15 and 15 % larger. The
  printed heights are those of the corrected picture.
