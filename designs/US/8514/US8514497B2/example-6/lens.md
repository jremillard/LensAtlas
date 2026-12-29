# Zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.46 to 5.76

- lens: US8514497B2/example-6
- source: US8514497B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.61
- f_number: 3.46 to 5.76
- half_field_deg: 36.99 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 5.15 to 14.61 mm at f/3.46
to 5.76, with a half field of 36.99 to 14.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.46 | 36.99 | 10.64 | 6.44 | 1.002161 |
| 2 | 9.88 | 4.61 | 21.44 | 3 | 9.81 | 0.991626 |
| 3 | 14.61 | 5.76 | 14.87 | 0.3 | 13.17 | 0.999376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.55 | 0.8 | 2.095 / 29.4 | element 1 |
| 2 | 5.966 | 1.41 | air |  |
| 3 | 10.52 | 1.4 | 2.10225 / 16.8 | element 2, asphere |
| 4 | 29.393 | d4 | air |  |
| 5 | 3.467 | 1.6 | 1.6968 / 55.5 | element 3, asphere |
| 6 | -22.657 | 0.08 | air | asphere |
| 7 | 20.81 | 0.8 | 1.84666 / 23.8 | element 4 |
| 8 | 4.178 | 0.51 | air | asphere |
| 9 | -6.301 | 0.8 | 1.48749 / 70.2 | element 5 |
| 10 | -4.842 | d10 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.54342E-04 | 4.89477E-07 | 3.77782E-07 | -6.13793E-09 |
| 5 | -1.76777 | 5.42742E-03 | 4.23089E-04 | -7.92812E-05 | 1.52723E-05 |
| 6 | 0 | 2.47308E-03 | 7.79563E-04 | -2.17598E-04 | 2.93527E-05 |
| 8 | -0.0139105 | 4.29239E-03 | 3.58741E-04 | 4.10427E-05 | 6.0976E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.99 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.88 | mm | 0.0395 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.44 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 14.61 | mm | 0.0584 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.87 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `ih_2` (calculated 5.17098): the printed height is that without distortion.
