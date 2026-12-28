# Zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.18

- lens: US8514497B2/example-1
- source: US8514497B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 20.85
- f_number: 2.88 to 6.18
- half_field_deg: 41.17 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.43 to 20.85 mm at f/2.88
to 6.18, with a half field of 41.17 to 10.53 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.88 | 41.17 | 13.23 | 3.32 | 2.63 | 0.988661 |
| 2 | 12.57 | 4.53 | 17.13 | 2.75 | 12.88 | 2.49 | 0.967505 |
| 3 | 20.85 | 6.18 | 10.53 | 0.48 | 22.44 | 2.35 | 0.943375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -481.789 | 1.05 | 1.91082 / 35.3 | element 1, asphere |
| 2 | 5.55 | 1.82 | air | asphere |
| 3 | 9.397 | 1.52 | 2.10225 / 16.8 | element 2 |
| 4 | 16.651 | d4 | air |  |
| 5 | 5.797 | 1.56 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 117.422 | 0.2 | air |  |
| 7 | 7.626 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | -27.267 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.934 | 0.86 | air |  |
| 10 | 974.786 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -13.197 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 51.173 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -20.163 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.35727E-06 | 1.47334E-06 | -1.42102E-08 | 0 |
| 2 | -2.429 | 1.32442E-03 | -1.7304E-05 | 4.97598E-07 | -5.2631E-09 |
| 5 | -0.255852 | -3.19809E-04 | -7.69713E-06 | 5.94453E-07 | -5.01903E-08 |
| 13 | -831.012 | 4.71327E-04 | -3.30079E-05 | 1.21214E-06 | -1.84005E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.17 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.57 | mm | 0.0503 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.13 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.85 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 3.27136): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.943375): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 0.9434.
