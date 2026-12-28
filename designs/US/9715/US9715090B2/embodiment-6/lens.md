# Zoom lens, 17 elements, 4.29 to 146.39 mm, f/1.65 to 5

- lens: US9715090B2/embodiment-6
- source: US9715090B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.29 to 146.39
- f_number: 1.65 to 5
- half_field_deg: 34.94 to 1.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 4.29 to 146.39
mm at f/1.65 to 5, with a half field of 34.94 to 1.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.29 | 1.65 | 34.94 | 0.6 | 29.6 | 5.88 | 4.29 |
| 2 | 59.58 | 4.58 | 2.88 | 25.78 | 4.42 | 2.01 | 8.16 |
| 3 | 146.39 | 5 | 1.17 | 29.21 | 0.99 | 9.67 | 0.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.53 | 1.3 | 2.00069 / 25.5 | element 1 |
| 2 | 33.828 | 5.14 | 1.43875 / 94.9 | element 2 |
| 3 | 508.759 | 0.1 | air |  |
| 4 | 39.119 | 2.88 | 1.497 / 81.5 | element 3 |
| 5 | 115.074 | 0.1 | air |  |
| 6 | 29.746 | 3.15 | 1.67776 / 57.9 | element 4 |
| 7 | 87.21 | d7 | air |  |
| 8 | 96.118 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.362 | 2.92 | air |  |
| 10 | -22.4 | 1.2 | 1.95906 / 17.5 | element 6 |
| 11 | -11.647 | 0.4 | 2.001 / 29.1 | element 7 |
| 12 | 29.403 | 0.1 | air |  |
| 13 | 15.877 | 2.3 | 1.95906 / 17.5 | element 8 |
| 14 | -21.598 | 0.4 | 2.001 / 29.1 | element 9 |
| 15 | -11361.397 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 17.56 | 2.22 | 1.76802 / 49.2 | element 10, asphere |
| 18 | 324.482 | 0.1 | air | asphere |
| 19 | 27.159 | 1.92 | 1.43875 / 94.9 | element 11 |
| 20 | -190.306 | 0.1 | air |  |
| 21 | 72.053 | 0.6 | 1.94436 / 23.6 | element 12 |
| 22 | 31.893 | d22 | air |  |
| 23 | 30.396 | 1.71 | 1.55332 / 71.7 | element 13, asphere |
| 24 | -36.711 | 0.1 | air |  |
| 25 | 19.678 | 0.5 | 1.95906 / 17.5 | element 14 |
| 26 | 13.484 | 2.92 | 1.43875 / 94.9 | element 15 |
| 27 | -21.276 | d27 | air |  |
| 28 | -21.221 | 0.5 | 1.9996 / 29.3 | element 16 |
| 29 | 9.841 | 1.37 | air |  |
| 30 | 45.847 | 1.33 | 1.80816 / 22.8 | element 17 |
| 31 | -12.172 | 0.5 | air |  |
| 32 | infinity | 2.2 | 1.516 / 64.2 |  |
| 33 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.39995E-05 | 6.36518E-08 | 9.11597E-10 | -6.90885E-12 |
| 18 | 0 | 8.91588E-06 | 2.52342E-07 | 0 | 0 |
| 23 | 0 | -1.25889E-04 | 7.07707E-07 | -1.12887E-08 | 1.35577E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.29 | mm | 0.0172 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.94 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 59.58 | mm | 0.238 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0298 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.88 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 146.39 | mm | 0.586 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.0732 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.17 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 5.87059): printed BF 5.84 is the thickness sum (0.50 +
  2.2/1.516 + 3.89 = 5.841), as in the file; paraxial focus is 5.87 from the rounded data.
- **Doubtful values** `ih_1` (calculated 2.79372), `ih_2` (calculated 3.06005), `ih_3` (calculated
  3.10454): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 5.8811): same, paraxial focus 5.88.
- **Doubtful value** `bf_3` (calculated 5.94377): same, paraxial focus 5.94.
