# Zoom lens, 14 elements, 6.064 to 29.954 mm, f/3.96 to 4.9

- lens: US8018659B2/example-6
- source: US8018659B2
- example: Numerical Example 6, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.064 to 29.954
- f_number: 3.96 to 4.9
- half_field_deg: 37.3 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 8 aspheric surfaces. The focal
length is 6.064 to 29.954 mm at f/3.96 to 4.9, with a half field of 37.3 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.0643 | 3.9605 | 37.3 | 0.59281 | 8.89327 | 5.61102 | 3.04769 | 5.0789 |
| 2 | 13.52278 | 4.0905 | 15.7 | 5.69004 | 3.78953 | 5.14474 | 2.83493 | 5.73353 |
| 3 | 29.95434 | 4.9 | 7.2 | 8.0842 | 1.4019 | 1.2011 | 11.03702 | 1.49967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -819.5878 | 0.8 | 2.14352 / 17.77 | element 1 |
| 2 | 14.9834 | 1.7 | air |  |
| 3 | infinity | 10.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 32.6307 | 2.3 | 1.883 / 40.76 | element 2 |
| 6 | -34.8939 | 0.15 | air |  |
| 7 | 24.7787 | 2.5 | 1.8061 / 40.92 | element 3, asphere |
| 8 | -26.9185 | 0.1 | 1.63494 / 23.22 | element 4, asphere |
| 9 | -46.7965 | d9 | air | asphere |
| 10 | -82.3288 | 0.5 | 1.83481 / 42.71 | element 5 |
| 11 | 10.698 | 1.2 | air | asphere |
| 12 | -16.2705 | 0.5 | 1.816 / 46.62 | element 6 |
| 13 | 6.3195 | 1.4 | 1.92286 / 20.88 | element 7 |
| 14 | 35.7854 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 5.8621 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 17 | -91.4272 | 0.15 | air | asphere |
| 18 | 9.279 | 1.6 | 1.6968 / 55.53 | element 9 |
| 19 | -18.8886 | 0.2 | 1.63494 / 23.22 | element 10 |
| 20 | -49.2783 | 0.5 | 2.00069 / 25.46 | element 11 |
| 21 | 4.2057 | d21 | air |  |
| 22 | 16.6942 | 1.6 | 1.5254 / 56.25 | element 12, asphere |
| 23 | -27.2535 | d23 | air |  |
| 24 | -11.0525 | 0.6 | 2.14352 / 17.77 | element 13 |
| 25 | -36.9413 | 0.15 | air |  |
| 26 | 38.1188 | 3.4 | 1.48749 / 70.23 | element 14 |
| 27 | -7.0763 | 0.7 | air | asphere |
| 28 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.7999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.0484 | 1.4563E-05 | -7.6488E-07 | 4.4586E-09 |
| 8 | 0.0031 | -1.3425E-04 | 2.6003E-06 | 6.4483E-09 |
| 9 | -0.0028 | 1.004E-04 | -2.1816E-06 | 9.3935E-09 |
| 11 | -0.9165 | 8.7967E-05 | 6.6746E-06 | 1.7677E-07 |
| 16 | -0.6217 | 3.4602E-04 | 2.3472E-05 | 1.9916E-06 |
| 17 | 1.5587 | 9.2867E-04 | 2.5002E-05 | 4.2526E-06 |
| 22 | -0.5835 | -1.171E-04 | -3.2496E-06 | -6.5599E-07 |
| 27 | -0.0556 | 1.3775E-03 | -9.2249E-05 | 1.7867E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0643 | mm | 0.0243 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79985 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 13.52278 | mm | 0.0541 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79985 | mm | 0.00676 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.7 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 29.95434 | mm | 0.12 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79985 | mm | 0.015 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.812214): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.812.
