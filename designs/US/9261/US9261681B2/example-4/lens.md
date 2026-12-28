# Zoom lens, 8 elements, 2.99 to 16.99 mm, f/2.88 to 6.08

- lens: US9261681B2/example-4
- source: US9261681B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.99 to 16.99
- f_number: 2.88 to 6.08
- half_field_deg: 47.82 to 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 2.99 to 16.99 mm
at f/2.88 to 6.08, with a half field of 47.82 to 12.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.99 | 2.88 | 47.82 | 16.19 | 0.98 | 1.43 | 3.4 |
| 2 | 10.41 | 4.48 | 20.42 | 2.23 | 7.41 | 5.72 | 2.79 |
| 3 | 16.99 | 6.08 | 12.85 | 1.11 | 0.88 | 23.61 | 1.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1608.768 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.359 | 2.7 | air | asphere |
| 3 | 10.245 | 1.65 | 2.14352 / 17.8 | element 2 |
| 4 | 18.593 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.746 | 1.82 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -1172.466 | 0.2 | air | asphere |
| 8 | 7.147 | 0.85 | 1.497 / 81.5 | element 4 |
| 9 | 22.087 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.879 | 0.93 | air |  |
| 11 | -31.266 | 1.21 | 1.55332 / 71.7 | element 6 |
| 12 | -5.89 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 19.517 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 11.527 | d15 | air |  |
| 16 | 18.771 | 1.52 | 1.58313 / 59.4 | element 8 |
| 17 | -19.03 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 38643.7 | -1.33554E-04 | 3.44942E-06 | -4.47109E-08 | 1.96455E-10 |
| 2 | -1.69812 | 1.02927E-03 | -1.96651E-05 | 4.59765E-07 | -6.47461E-09 |
| 6 | -0.462797 | -2.35353E-04 | -2.00046E-05 | 8.72034E-07 | -2.05809E-07 |
| 7 | -43658.1 | 3.56471E-04 | -1.23589E-05 | 1.47315E-08 | -2.78856E-07 |
| 12 | -0.0499141 | -1.25999E-04 | -3.96474E-05 | 2.04194E-07 | 5.54155E-09 |
| 17 | -11.8736 | 7.3777E-04 | -4.66081E-05 | 1.3996E-06 | -1.10818E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.99 | mm | 0.012 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.23 | mm | 0.0169 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.82 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.41 | mm | 0.0416 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.62 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.42 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 16.99 | mm | 0.068 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.38 | mm | 0.00952 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.85 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.80701), `ih_2` (calculated 4.00689), `ih_3` (calculated
  4.01466): the printed height is that without distortion.
