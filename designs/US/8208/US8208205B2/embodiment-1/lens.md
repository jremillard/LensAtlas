# Zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6

- lens: US8208205B2/embodiment-1
- source: US8208205B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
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
the same". It has 5 elements and 5 aspheric surfaces. The focal length is 6.45 to 18.38 mm at f/3.29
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
| 1 | 6.45 | 3.29 | 31.03 | 12.73 | 9 | 1.018448 |
| 2 | 12.42 | 4.44 | 17.35 | 3.45 | 13.51 | 1.025523 |
| 3 | 18.38 | 5.6 | 11.92 | 0.2 | 18.01 | 1.037243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.804 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 7.144 | 1.68 | air | asphere |
| 3 | 13.361 | 1.7 | 1.9211 / 22.4 | element 2, asphere |
| 4 | 55.36 | d4 | air |  |
| 5 | 4.9 | 1.9 | 1.76802 / 49.2 | element 3, stop, asphere |
| 6 | -98.8 | 0.13 | air | asphere |
| 7 | 38.88 | 0.9 | 1.84666 / 23.8 | element 4 |
| 8 | 5.665 | 0.6 | air | asphere |
| 9 | -11.172 | 0.7 | 1.59201 / 67 | element 5 |
| 10 | -5.927 | d10 | air |  |
| 11 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.402199 | -1.41178E-04 | -1.83832E-06 | -1.15962E-07 | -1.27363E-08 |
| 3 | -5.26684 | 4.03541E-04 | 1.47163E-06 | -1.20687E-07 | 1.06321E-10 |
| 5 | 0.0129692 | 3.15179E-04 | 4.746E-05 | -1.50081E-06 | 2.97778E-07 |
| 6 | 0 | 2.35966E-03 | -1.91681E-05 | 0 | 0 |
| 8 | -0.671535 | 5.34148E-04 | 1.62007E-04 | -1.11914E-06 | 1.92201E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.03 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.35 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.38 | mm | 0.0735 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.92 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih_1` (calculated 3.39538): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 3.79269): printed image height 3.88 includes uncorrected
  barrel distortion; the traced real chief ray at the printed field angle gives 3.79.
