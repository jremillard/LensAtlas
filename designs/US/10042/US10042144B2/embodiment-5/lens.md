# Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.48 to 5.09

- lens: US10042144B2/embodiment-5
- source: US10042144B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 72.8
- f_number: 2.48 to 5.09
- half_field_deg: 41.36 to 10.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 13 elements
and 5 aspheric surfaces. The focal length is 15.45 to 72.8 mm at f/2.48 to 5.09, with a half field
of 41.36 to 10.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.48 | 41.36 | 0.85 | 26.42 | 3 | 3.14 | 5.26 | 7 |
| 2 | 33.94 | 3.86 | 21.84 | 6.52 | 8.48 | 7.89 | 2.5 | 3.25 | 16.51 |
| 3 | 72.8 | 5.09 | 10.58 | 29.28 | 0.4 | 10.84 | 4.56 | 2.5 | 24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.618 | 1.4 | 1.92286 / 18.9 | element 1 |
| 2 | 44.589 | 5.6 | 1.7725 / 49.6 | element 2 |
| 3 | 348.313 | d3 | air |  |
| 4 | 182.095 | 1.1 | 1.83481 / 42.7 | element 3 |
| 5 | 15.581 | 7.85 | air |  |
| 6 | -45.701 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 125.993 | 0.1 | air |  |
| 8 | 35.33 | 2.8 | 1.95906 / 17.5 | element 5 |
| 9 | 148.05 | d9 | air |  |
| 10 | 14.728 | 3.5 | 1.7433 / 49.3 | element 6, asphere |
| 11 | 28.062 | 0.47 | air | asphere |
| 12 | 10.873 | 3 | 1.497 / 81.5 | element 7 |
| 13 | 60.677 | 0.6 | 1.84666 / 23.8 | element 8 |
| 14 | 15.166 | 1.92 | air |  |
| 15 | 18.861 | 2 | 1.55332 / 71.7 | element 9 |
| 16 | 110.482 | 1.4 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | -394.854 | 0.8 | 1.85135 / 40.1 | element 10, asphere |
| 19 | 17.895 | 1.2 | 1.80809 / 22.8 | element 11 |
| 20 | 29.636 | d20 | air |  |
| 21 | 32.931 | 3.8 | 1.6968 / 55.5 | element 12 |
| 22 | -23.845 | d22 | air |  |
| 23 | -21.112 | 1.2 | 1.85135 / 40.1 | element 13 |
| 24 | -118.987 | d24 | air | asphere |
| 25 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.66711E-05 | -9.13915E-08 | 3.40042E-10 | 0 |
| 11 | 0 | 3.7195E-05 | -4.77987E-07 | 0 | 0 |
| 16 | 0 | 1.86746E-04 | 1.60647E-06 | 2.38978E-08 | 0 |
| 18 | 0 | -3.87605E-05 | 3.91886E-07 | -2.34568E-09 | 0 |
| 24 | 0 | -2.3664E-05 | 1.74635E-07 | -1.8112E-09 | 9.12312E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.12 | mm | 0.0365 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.36 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 33.94 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.63 | mm | 0.0745 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.84 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 26.12 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.58 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 11.605): the printed height is that without distortion.
