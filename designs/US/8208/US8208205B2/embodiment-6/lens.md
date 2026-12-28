# Zoom lens, 5 elements, 5.15 to 14.59 mm, f/3.33 to 5.76

- lens: US8208205B2/embodiment-6
- source: US8208205B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.59
- f_number: 3.33 to 5.76
- half_field_deg: 36.99 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 5 aspheric surfaces. The focal length is 5.15 to 14.59 mm at f/3.33
to 5.76, with a half field of 36.99 to 14.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.33 | 36.99 | 11.46 | 7.38 | 0.988332 |
| 2 | 9.87 | 4.54 | 21.45 | 3.73 | 11.09 | 0.985565 |
| 3 | 14.59 | 5.76 | 14.89 | 1 | 14.8 | 0.984299 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.42 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 5.205 | 1.6 | air | asphere |
| 3 | 17.424 | 1.5 | 1.902 / 25.1 | element 2, asphere |
| 4 | -52.689 | d4 | air |  |
| 5 | 3.74 | 1.8 | 1.59201 / 67 | element 3, stop, asphere |
| 6 | -29.796 | 0.1 | air | asphere |
| 7 | 16.107 | 1.05 | 1.744 / 44.8 | element 4 |
| 8 | -36.974 | 0.5 | 1.7552 / 27.5 | element 5 |
| 9 | 5.292 | d9 | air | asphere |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.750354 | 6.80714E-04 | 1.26025E-04 | -1.22116E-05 | 2.98472E-07 |
| 3 | 0 | 5.92022E-04 | 3.81647E-05 | -3.43511E-06 | 7.51687E-08 |
| 5 | 0 | -1.22588E-03 | -1.85994E-05 | -2.79059E-05 | 8.39605E-07 |
| 6 | 0 | -1.9874E-03 | 2.02827E-05 | 0 | 0 |
| 9 | 0 | 6.66263E-03 | 6.30092E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.99 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.87 | mm | 0.0395 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.45 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 14.59 | mm | 0.0584 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0073 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.89 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `ih_1` (calculated 3.29688), `ih_2` (calculated 3.77372): the printed height
  is that without distortion.
