# Zoom lens, 11 elements, 4.41 to 133.55 mm, f/2.08 to 5.76

- lens: US7880975B2/embodiment-2
- source: US7880975B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 133.55
- f_number: 2.08 to 5.76
- half_field_deg: 40.96 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 11 elements and 7 aspheric surfaces. The focal length is 4.41 to 133.55 mm at f/2.08 to 5.76,
with a half field of 40.96 to 1.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.08 | 40.96 | 0.64 | 16.1 | 10.84 | 3.91 | 6.7 |
| 2 | 11.2 | 3.02 | 18.88 | 11.65 | 10 | 2.76 | 8.27 | 9.85 |
| 3 | 133.55 | 5.76 | 1.64 | 33.48 | 0.32 | 0.89 | 25.76 | 0.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.332 | 1.7 | 1.84666 / 23.9 | element 1, asphere |
| 2 | 35.313 | 0.3 | air |  |
| 3 | 35.689 | 5.66 | 1.43875 / 95 | element 2 |
| 4 | 740.998 | 0.1 | air |  |
| 5 | 31.803 | 4.99 | 1.618 / 63.3 | element 3, asphere |
| 6 | 191.478 | d6 | air |  |
| 7 | -72.08 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 8 | 9.925 | 3.51 | air | asphere |
| 9 | -17.186 | 0.9 | 1.62041 / 60.3 | element 5 |
| 10 | 13.285 | 1.66 | 1.92286 / 18.9 | element 6 |
| 11 | -195.321 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.381 | 3.52 | 1.801 / 35 | element 7, asphere |
| 14 | 868.366 | 0.7 | air |  |
| 15 | 33.106 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 16 | 4.669 | 3.03 | 1.497 / 81.5 | element 9 |
| 17 | infinity | d17 | air |  |
| 18 | 21.826 | 2.4 | 1.83481 / 42.7 | element 10, asphere |
| 19 | -10.216 | 0.5 | 1.84666 / 23.9 | element 11 |
| 20 | -34.417 | d20 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0157262 | 6.81543E-07 | -9.36881E-10 | -1.39653E-13 | 4.90456E-16 |
| 5 | -0.595662 | 7.38431E-07 | 2.08348E-09 | 1.39412E-12 | 9.59382E-16 |
| 7 | 71.7114 | 5.80513E-05 | 6.28084E-06 | -1.19491E-07 | 8.08601E-10 |
| 8 | 1.29222 | -1.83147E-04 | 3.55306E-06 | 2.39677E-07 | -7.25182E-09 |
| 13 | -0.827241 | 1.28383E-04 | 1.21406E-06 | 3.87356E-08 | -3.42505E-09 |
| 15 | -133.024 | 3.48819E-04 | -1.90377E-05 | 7.4605E-07 | -2.41929E-09 |
| 18 | 4.36999 | -4.16141E-05 | -1.50184E-06 | 4.6088E-08 | -5.89428E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.34 | mm | 0.0334 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.96 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.49 | mm | 0.046 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.88 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 133.55 | mm | 0.534 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.3 | mm | 0.0668 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.64 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.43689): the printed height is that without distortion.
