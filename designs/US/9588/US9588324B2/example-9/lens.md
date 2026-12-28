# Zoom lens, 12 elements, 12.2 to 35.14 mm, f/1.8 to 2.42

- lens: US9588324B2/example-9
- source: US9588324B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.2 to 35.14
- f_number: 1.8 to 2.42
- half_field_deg: 46.09 to 17.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 7 aspheric surfaces. The focal length is 12.2 to 35.14 mm at f/1.8 to
2.42, with a half field of 46.09 to 17.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.2 | 1.8 | 46.085 | 0.5 | 6.68 | 8.36 | 6.81 | 0.5 |
| 2 | 20.7 | 2.2 | 28.38 | 10.19 | 4.48 | 4.46 | 4.68 | 7.77 |
| 3 | 35.14 | 2.42 | 17.27 | 15.03 | 3.5 | 0.85 | 2.23 | 20.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.584 | 5.45 | 1.497 / 81.61 | element 1 |
| 2 | 337.853 | d2 | air |  |
| 3 | 95.496 | 0.7 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 12.588 | 7.63 | air | asphere |
| 5 | -34.254 | 0.7 | 1.83481 / 42.71 | element 3 |
| 6 | -972.836 | 2.29 | 1.94595 / 17.98 | element 4 |
| 7 | -32.533 | d7 | air |  |
| 8 | -16 | 0.7 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -33.171 | d9 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 21.932 | 6.55 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -31.482 | 0.5 | air | asphere |
| 13 | 16.592 | 7 | 1.497 / 81.61 | element 7 |
| 14 | -21.663 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 86.054 | 2 | air |  |
| 16 | -4928.515 | 0.7 | 1.85135 / 40.1 | element 9 |
| 17 | 11.226 | 7 | 1.58313 / 59.38 | element 10 |
| 18 | -20.445 | d18 | air | asphere |
| 19 | -43.014 | 3.25 | 1.92286 / 20.88 | element 11 |
| 20 | -17.608 | 1.85 | air |  |
| 21 | -13.818 | 0.8 | 1.85135 / 40.1 | element 12 |
| 22 | -56.995 | d22 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.07752E-06 | -1.37255E-08 | -1.48761E-11 |
| 4 | 0 | 1.81161E-06 | 7.45026E-08 | 0 |
| 8 | 0 | 1.87518E-05 | 9.16393E-08 | 0 |
| 11 | 0 | -5.56716E-06 | 2.79877E-08 | -4.45588E-11 |
| 12 | 0 | 2.98246E-05 | -1.94313E-08 | 0 |
| 18 | 0 | 8.01803E-05 | 1.45857E-07 | 9.9859E-10 |
| 22 | 0 | -4.46427E-05 | -2.33168E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.085 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 20.7 | mm | 0.0828 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.38 deg, position 2 | 11 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 35.14 | mm | 0.141 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.27 deg, position 3 | 11 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
