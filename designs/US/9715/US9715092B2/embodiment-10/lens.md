# Zoom lens, 11 elements, 1.71 to 8.56 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-10
- source: US9715092B2
- example: Embodiment 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.71 to 8.56
- f_number: 1.6 to 3.5
- half_field_deg: 89.74 to 26.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 1.71 to 8.56 mm
at f/1.6 to 3.5, with a half field of 89.74 to 26.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1.71 | 1.6 | 89.74 | 33.11 | 1.67 | 3.39 |
| 2 | 2.77 | 1.89 | 90.21 | 17.98 | 1.59 | 5.62 |
| 3 | 8.56 | 3.5 | 26.73 | 1.47 | 1.63 | 17.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.691 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 10.001 | 4.91 | air |  |
| 3 | 44.432 | 0.8 | 1.788 / 47.4 | element 2 |
| 4 | 7.981 | 3.64 | air |  |
| 5 | -432.818 | 0.5 | 1.755 / 52.3 | element 3 |
| 6 | 14.102 | 1.26 | air |  |
| 7 | 14.377 | 2.36 | 1.95906 / 17.5 | element 4 |
| 8 | 38.724 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 9.716 | 2.98 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -33.063 | 2.59 | air | asphere |
| 12 | 34.349 | 1.53 | 1.497 / 81.5 | element 6 |
| 13 | -16.775 | 0.4 | 1.883 / 40.8 | element 7 |
| 14 | 42.341 | 0.13 | air |  |
| 15 | 11.276 | 1.61 | 1.497 / 81.5 | element 8 |
| 16 | -30.055 | 0.4 | 1.91082 / 35.3 | element 9 |
| 17 | 11.924 | 0.25 | air |  |
| 18 | 12.868 | 1.89 | 1.6968 / 55.5 | element 10 |
| 19 | -12.785 | d19 | air |  |
| 20 | 42.92 | 0.8 | 1.85135 / 40.1 | element 11, asphere |
| 21 | 35.08 | d21 | air | asphere |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.0883459 | -1.14811E-04 | 5.57176E-07 | 2.19466E-09 | 0 | 0 |
| 11 | 2.36941 | 6.74315E-05 | 1.67148E-06 | -1.66281E-09 | 0 | 0 |
| 20 | 0 | -1.30255E-03 | -1.07107E-06 | -1.06843E-06 | 1.84286E-08 | 2.99759E-09 |
| 21 | 0 | -1.0911E-03 | 5.67614E-06 | -1.31367E-06 | 5.79101E-08 | 2.23959E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.71 | mm | 0.00684 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.21 | mm | 0.0248 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 2.77 | mm | 0.0111 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.44 | mm | 0.0338 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 8.56 | mm | 0.0342 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.1 | mm | 0.0804 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 26.73 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.4 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
