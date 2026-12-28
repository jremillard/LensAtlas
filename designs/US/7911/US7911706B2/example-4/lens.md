# Zoom lens, 12 elements, 4.76 to 13.6 mm, f/3.35 to 4.94

- lens: US7911706B2/example-4
- source: US7911706B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 13.6
- f_number: 3.35 to 4.94
- half_field_deg: 40.06 to 15.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 13.6 mm at f/3.35 to 4.94, with a half field of 40.06 to 15.04 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.35 | 40.06 | 1.2138 | 6.5459 | 5.7301 | 4.8182 | 0.599935 |
| 2 | 10.895 | 4.42 | 18.64 | 5.8763 | 1.8835 | 2.2438 | 8.3044 | 0.598219 |
| 3 | 13.6 | 4.94 | 15.04 | 6.7098 | 1.05 | 1.1 | 9.4483 | 0.597187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.0659 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 9.4663 | 1.74 | air |  |
| 3 | 19.9098 | 0.8 | 1.94594 / 17.98 | element 2 |
| 4 | 11.8056 | 1.95 | air |  |
| 5 | infinity | 10 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 16.0291 | 2.57 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -17.9853 | d8 | air |  |
| 9 | 61.2821 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 8.0895 | 1.27 | air | asphere |
| 11 | -11.8561 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 8.4147 | 1.31 | 1.94594 / 17.98 | element 6 |
| 13 | 737.0197 | d13 | air |  |
| 14 | 6.1454 | 1.49 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -27.6421 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 14.0938 | 1.85 | 1.6516 / 58.55 | element 8 |
| 18 | -4.0061 | 0.8 | 1.83481 / 42.71 | element 9 |
| 19 | 8.7909 | d19 | air |  |
| 20 | 10.9036 | 2.12 | 1.60602 / 57.44 | element 10 |
| 21 | -10.607 | 0.2 | air | asphere |
| 22 | 5.5336 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 34.8603 | 0.8 | 1.92286 / 20.88 | element 12 |
| 24 | 5.2528 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -5.023 | 7.0504E-05 | -1.2539E-06 | 1.4715E-08 | -1.3631E-10 |
| 10 | -10 | 2.2831E-03 | -1.0263E-04 | 4.6258E-06 | -1.9824E-08 |
| 14 | -0.6949 | 1.192E-04 | 1.9083E-05 | 5.5497E-07 | 4.4974E-09 |
| 21 | 2.0851 | 7.3914E-04 | 4.7542E-06 | 7.2955E-07 | -3.1537E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.895 | mm | 0.0436 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5999 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 13.6 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5998 | mm | 0.0068 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
