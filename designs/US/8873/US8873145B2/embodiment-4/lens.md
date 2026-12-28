# Zoom lens, 8 elements, 14.49 to 40.529 mm, f/3.64 to 5.82

- lens: US8873145B2/embodiment-4
- source: US8873145B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.529
- f_number: 3.64 to 5.82
- half_field_deg: 40.48 to 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 8 elements and 12 aspheric surfaces. The focal length is 14.49
to 40.529 mm at f/3.64 to 5.82, with a half field of 40.48 to 14.64 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4899 | 3.64031 | 40.4773 | 18.874 | 2.7324 | 4.692 | 14.198085 |
| 2 | 24.2335 | 5.30492 | 24.1527 | 7.4771 | 8.3624 | 5.6216 | 14.197556 |
| 3 | 40.5295 | 5.82497 | 14.6431 | 0.6582 | 17.4448 | 7.1489 | 14.195905 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.9 | 1.80139 / 45.4 | element 1, asphere |
| 2 | 9.9965 | 3.6058 | air | asphere |
| 3 | 17.0719 | 1.6622 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 28.7649 | d4 | air | asphere |
| 5 | 17.2335 | 1.9494 | 1.694 / 56.3 | element 3, asphere |
| 6 | -35.3104 | 1.0552 | air | asphere |
| 7 | infinity | 3.1277 | air | stop |
| 8 | 15.3201 | 0.4 | 1.8061 / 33.3 | element 4 |
| 9 | 6.7145 | 3.0951 | 1.497 / 81.6 | element 5 |
| 10 | -12.0311 | 0.5 | air |  |
| 11 | -54.882 | 0.4 | 1.54 / 56 | element 6, asphere |
| 12 | 13.2688 | d12 | air | asphere |
| 13 | -41.8457 | 0.6 | 1.854 / 40.4 | element 7, asphere |
| 14 | 27.7295 | d14 | air | asphere |
| 15 | 48.9066 | 3.6211 | 1.88202 / 37.2 | element 8, asphere |
| 16 | -36.5074 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.57427E-05 | -1.32744E-07 | 0 | 0 |
| 2 | 0 | -6.15065E-05 | 2.24315E-07 | 0 | 0 |
| 3 | 0 | -1.29488E-04 | 5.28895E-08 | 3.07124E-09 | 1.95031E-11 |
| 4 | 0 | -1.30285E-04 | -5.4878E-08 | 0 | 0 |
| 5 | 0 | -1.34224E-04 | 1.50304E-07 | 0 | 0 |
| 6 | 0 | -3.11109E-05 | 6.81604E-07 | 8.18975E-09 | -1.32095E-10 |
| 11 | 0 | 6.85977E-05 | 2.88568E-06 | 0 | 0 |
| 12 | 0 | 1.52226E-04 | 2.52703E-06 | -4.0491E-08 | -3.74572E-09 |
| 13 | 0 | 1.78019E-05 | -1.0232E-06 | 0 | 0 |
| 14 | 0 | 3.38629E-05 | -1.03637E-06 | 0 | 0 |
| 15 | 0 | -3.09714E-05 | 4.70375E-07 | -2.34372E-09 | 6.26523E-12 |
| 16 | 0 | -2.82431E-05 | 2.5379E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4899 | mm | 0.058 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4773 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 24.2335 | mm | 0.0969 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.5295 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
