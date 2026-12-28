# Zoom lens, 6 elements, 4.18 to 16.43 mm, f/2.88 to 6.08

- lens: US8665528B2/example-1
- source: US8665528B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.18 to 16.43
- f_number: 2.88 to 6.08
- half_field_deg: 39.18 to 13.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 6 aspheric surfaces. The focal length is 4.18 to 16.43 mm at f/2.88
to 6.08, with a half field of 39.18 to 13.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.18 | 2.88 | 39.18 | 13.09 | 4.09 | 3.45 | 0.500421 |
| 2 | 10.32 | 5.14 | 20.58 | 3.02 | 11.56 | 3.49 | 0.500708 |
| 3 | 16.43 | 6.08 | 13.27 | 0.46 | 19.03 | 3.54 | 0.508909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.506 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 5.1 | 2.22 | air | asphere |
| 3 | 8.741 | 2.2 | 2.14352 / 17.8 | element 2 |
| 4 | 13.045 | d4 | air |  |
| 5 | 4.726 | 2.11 | 1.85135 / 40.1 | element 3, asphere |
| 6 | -241.727 | 0.68 | 1.80518 / 25.5 | element 4 |
| 7 | 3.756 | 0.62 | air |  |
| 8 | 8.916 | 1.3 | 1.55332 / 71.7 | element 5, asphere |
| 9 | -9.327 | 0.46 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 33.968 | 1.4 | 1.58313 / 59.5 | element 6, asphere |
| 12 | -21.711 | d12 | air | asphere |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.12757 | 5.22323E-04 | 7.48195E-06 | -3.17601E-07 | 1.1417E-08 | -1.72097E-10 | 6.97497E-13 |
| 5 | -0.953205 | 5.79473E-04 | -6.57755E-06 | 1.61607E-06 | 0 | 0 | 0 |
| 8 | -21.4952 | 2.90082E-03 | -9.59881E-05 | -3.0503E-05 | 0 | 0 | 0 |
| 9 | -0.162937 | -1.02222E-03 | 1.72899E-04 | -5.30654E-05 | 0 | 0 | 0 |
| 11 | 26.7092 | 7.51691E-04 | -1.69912E-05 | 1.21998E-06 | 1.06676E-10 | 2.56854E-10 | 0 |
| 12 | -51.9998 | 5.51747E-04 | 6.35788E-06 | 6.77639E-07 | 2.81985E-09 | 9.35952E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.18 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.18 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.32 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.58 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.43 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52 | mm | 0.00822 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.27 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.500421): printed BF 0.52, the table's paraxial focus is
  0.500.
- **Doubtful values** `ih_1` (calculated 2.95179), `ih_3` (calculated 3.96088): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.500708): printed BF 0.52, paraxial focus 0.501.
- **Doubtful value** `bf_3` (calculated 0.508909): printed BF 0.52, paraxial focus 0.509.
