# Zoom lens, 11 elements, 20.61 to 58.5 mm, f/4.64 to 6.49

- lens: US12517333B2/example-6
- source: US12517333B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 58.5
- f_number: 4.64 to 6.49
- half_field_deg: 41.17 to 19.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 5 aspheric surfaces. The focal length is 20.61 to 58.5 mm at
f/4.64 to 6.49, with a half field of 41.17 to 19.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.64 | 41.17 | 46.04 | 2.3 | 7.15 | 9.71 | 1.3 | 10.49 |
| 2 | 39.47 | 5.88 | 26.75 | 13.39 | 4.06 | 9.97 | 5.12 | 18.46 | 11.09 |
| 3 | 58.5 | 6.49 | 19.41 | 1.02 | 5.83 | 10.76 | 2.57 | 35.61 | 11.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.05 | 1.4 | 1.63854 / 55.4 | element 1 |
| 2 | 22.276 | 17.49 | air |  |
| 3 | -59.262 | 2.8 | 1.5311 / 55.9 | element 2, asphere |
| 4 | -858.745 | 0.15 | air | asphere |
| 5 | 46.234 | 3.3 | 1.92286 / 20.9 | element 3 |
| 6 | 79.048 | d6 | air |  |
| 7 | 21.043 | 4.64 | 1.804 / 46.5 | element 4 |
| 8 | 172.624 | 2.15 | air |  |
| 9 | -5060.863 | 4 | 1.73037 / 32.2 | element 5 |
| 10 | 13.782 | 0.37 | air |  |
| 11 | 17.389 | 4.12 | 1.755 / 52.3 | element 6 |
| 12 | -278.333 | 1.71 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -66.256 | 1.2 | 1.82165 / 24 | element 7, asphere |
| 15 | -282.44 | 3.65 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -129.496 | 4.64 | 1.59522 / 67.7 | element 8 |
| 18 | -13.532 | 1 | 1.72916 / 54.7 | element 9 |
| 19 | -22.824 | d19 | air |  |
| 20 | 110.948 | 2.98 | 1.5311 / 55.9 | element 10, asphere |
| 21 | 29.174 | d21 | air | asphere |
| 22 | 154.476 | 2.41 | 1.98612 / 16.5 | element 11 |
| 23 | -14900.415 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.47198E-05 | -8.08847E-08 | 1.65476E-10 | -1.37297E-13 | 3.16753E-17 |
| 4 | -8617.13 | 1.91654E-05 | -6.74993E-08 | 7.58767E-11 | 1.07307E-13 | -2.66741E-16 |
| 14 | 0 | -9.45333E-06 | 1.17313E-07 | -6.37183E-12 | 2.95045E-11 | 0 |
| 20 | 0 | -1.23685E-04 | 4.03138E-07 | 6.98371E-10 | -1.74137E-11 | 5.43473E-14 |
| 21 | 0 | -1.34776E-04 | 5.78897E-07 | -1.36238E-09 | -2.66916E-12 | 1.50537E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.49 | mm | 0.042 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.17 deg, position 1 | 18.02 | mm | 0.36 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 39.47 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.09 | mm | 0.0444 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.75 deg, position 2 | 19.9 | mm | 0.398 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 58.5 | mm | 0.234 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.41 deg, position 3 | 20.61 | mm | 0.412 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 15.3937), `ih_2` (calculated 19.1453): the printed height
  is that without distortion.
