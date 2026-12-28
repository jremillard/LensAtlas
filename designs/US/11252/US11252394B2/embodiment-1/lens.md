# Wide-angle lens, 11 elements, 5.57 mm, f/2.8

- lens: US11252394B2/embodiment-1
- source: US11252394B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.8
- half_field_deg: 89.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and imaging apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 5.57 mm at
f/2.8, with a half field of 89.8 degrees.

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
- Half field: 89.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.782 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.263 | 7.49 | air |  |
| 3 | 14.582 | 0.95 | 2.001 / 29.1 | element 2 |
| 4 | 8.736 | 4.58 | air |  |
| 5 | -40.268 | 1 | 1.772 / 50 | element 3 |
| 6 | 18.947 | 2.55 | air |  |
| 7 | 19.251 | 3.23 | 1.68134 / 31.9 | element 4 |
| 8 | -25.358 | 0.5 | air |  |
| 9 | 44.5 | 0.8 | 1.43875 / 94.7 | element 5 |
| 10 | 13.913 | 4 | air |  |
| 11 | infinity | 13.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.5 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 19.58 | 3.29 | 1.5231 / 50.8 | element 6 |
| 15 | -11.282 | 1 | 1.95375 / 32.3 | element 7 |
| 16 | -16.753 | 1.01 | air |  |
| 17 | infinity | 13.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 1.56 | air |  |
| 19 | 37.785 | 1.46 | 1.58313 / 59.4 | element 8, asphere |
| 20 | 101.565 | 0.1 | air |  |
| 21 | 11.866 | 4.98 | 1.43875 / 94.7 | element 9 |
| 22 | -18.915 | 0.75 | 2.0033 / 28.3 | element 10 |
| 23 | 19.599 | 0.5 | air |  |
| 24 | 19.286 | 4.78 | 1.43875 / 94.7 | element 11 |
| 25 | -16.809 | 13.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -4.90105E-05 | -1.57449E-08 | -1.85511E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
