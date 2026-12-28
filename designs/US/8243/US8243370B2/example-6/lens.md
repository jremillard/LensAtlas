# Zoom lens, 7 elements, 6.18 to 21.84 mm, f/2.06 to 5.05

- lens: US8243370B2/example-6
- source: US8243370B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 21.84
- f_number: 2.06 to 5.05
- half_field_deg: 33.39 to 11.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 5 aspheric surfaces. The focal length is 6.18 to 21.84 mm at f/2.06 to 5.05, with a
half field of 33.39 to 11.96 degrees. The table gives 3 positions.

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
| 1 | 6.18 | 2.06 | 33.39 | 16.8 | 5.09 | 3.48 |
| 2 | 14 | 3.62 | 18.29 | 5.02 | 14.66 | 3.46 |
| 3 | 21.84 | 5.05 | 11.96 | 1.68 | 24.23 | 3.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22050.281 | 1.4 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.673 | 2.7 | air | asphere |
| 3 | 12.573 | 1.9 | 1.94595 / 18 | element 2 |
| 4 | 24.746 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.4 | air |  |
| 7 | 7.629 | 3 | 1.76753 / 49.3 | element 3, asphere |
| 8 | 274.291 | 0.33 | air | asphere |
| 9 | 8.757 | 1.55 | 1.83481 / 42.7 | element 4 |
| 10 | 62.61 | 0.85 | 2.00069 / 25.5 | element 5 |
| 11 | 4.514 | 1.25 | air |  |
| 12 | 22.886 | 3.1 | 1.76753 / 49.3 | element 6 |
| 13 | -22.652 | 0.2 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 20.375 | 1.9 | 1.60311 / 60.6 | element 7 |
| 16 | -227.361 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.41638E-04 | 2.43499E-06 | -1.08799E-08 | -8.08848E-11 |
| 2 | -2.37809 | 5.52232E-04 | -9.41771E-06 | 2.91509E-07 | -3.62121E-09 |
| 7 | -0.268719 | -9.9685E-05 | -2.28406E-07 | -1.65409E-08 | -4.67934E-10 |
| 8 | 3553.01 | 6.20168E-05 | -1.41413E-07 | 3.03537E-08 | -5.26369E-09 |
| 13 | -2.9722 | -3.95134E-04 | -5.34539E-06 | -8.27917E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.39 deg, position 1 | 4.07 | mm | 0.0814 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.29 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 21.84 | mm | 0.0874 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.96 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.6113), `ih_2` (calculated 4.51126): the printed height is
  that without distortion.
