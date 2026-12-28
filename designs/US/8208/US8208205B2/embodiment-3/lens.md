# Zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6

- lens: US8208205B2/embodiment-3
- source: US8208205B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.38
- f_number: 3.29 to 5.6
- half_field_deg: 31.03 to 11.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.45 to 18.38 mm at f/3.29
to 5.6, with a half field of 31.03 to 11.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.29 | 31.03 | 12.93 | 8.23 | 0.998697 |
| 2 | 12.42 | 4.43 | 17.35 | 3.51 | 12.39 | 0.99578 |
| 3 | 18.38 | 5.6 | 11.92 | 0.2 | 16.54 | 1.010903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.995 | 0.7 | 1.90366 / 31.3 | element 1 |
| 2 | 7.02 | 1.51 | air |  |
| 3 | 10.93 | 1.4 | 2.14352 / 17.8 | element 2, asphere |
| 4 | 22.217 | d4 | air |  |
| 5 | 4.891 | 1.8 | 1.8061 / 40.4 | element 3, stop, asphere |
| 6 | -10.415 | 0.06 | air | asphere |
| 7 | -16.162 | 1 | 1.83917 / 23.9 | element 4 |
| 8 | 5.97 | 0.75 | air | asphere |
| 9 | -6.129 | 0.7 | 1.48749 / 70.2 | element 5 |
| 10 | -4.268 | d10 | air |  |
| 11 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.69839 | 2.32329E-04 | 7.87516E-07 | 5.28903E-08 | -3.49647E-10 |
| 5 | -0.0164111 | 2.67855E-04 | 5.6799E-05 | -1.13576E-06 | 5.81917E-07 |
| 6 | 0 | 2.23721E-03 | 0 | 0 | 0 |
| 8 | -0.166762 | 1.14342E-03 | 1.63248E-04 | -1.56668E-05 | 5.16928E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.03 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.35 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.38 | mm | 0.0735 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.92 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih_1` (calculated 3.40343): the printed height is that without distortion.
