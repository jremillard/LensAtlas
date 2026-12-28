# Zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.39 to 5.76

- lens: US8208205B2/embodiment-8
- source: US8208205B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 18.94
- f_number: 3.39 to 5.76
- half_field_deg: 30.11 to 11.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.68 to 18.94 mm at f/3.39
to 5.76, with a half field of 30.11 to 11.56 degrees. The table gives 3 positions.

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
| 1 | 6.68 | 3.39 | 30.11 | 13.78 | 11.11 | 0.993651 |
| 2 | 12.81 | 4.57 | 16.83 | 4.33 | 16.1 | 1.019547 |
| 3 | 18.94 | 5.76 | 11.56 | 1 | 21.1 | 1.039212 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.066 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 7.264 | 1.73 | air | asphere |
| 3 | 13.362 | 1.5 | 1.84666 / 23.8 | element 2 |
| 4 | 246.836 | d4 | air |  |
| 5 | 5.017 | 2 | 1.59201 / 67 | element 3, stop, asphere |
| 6 | -9.559 | 0.23 | air | asphere |
| 7 | -5.388 | 1.05 | 1.66672 / 48.3 | element 4 |
| 8 | -5.677 | 0.1 | air |  |
| 9 | 87.144 | 0.5 | 1.7552 / 27.5 | element 5 |
| 10 | 7.543 | d10 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.330479 | -2.45765E-04 | 8.37793E-06 | -6.65542E-07 | 1.51995E-08 |
| 5 | 0 | -5.6144E-04 | -1.79268E-05 | -4.34827E-06 | 8.95422E-08 |
| 6 | 0 | -7.6784E-04 | 7.64241E-06 | 0 | 0 |
| 10 | 0 | 2.40221E-03 | 8.80635E-05 | 3.31171E-06 | 1.42656E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.68 | mm | 0.0267 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.11 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.98 | mm | 0.00641 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.83 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 18.94 | mm | 0.0758 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.98 | mm | 0.00947 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.56 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `bf_1` (calculated 0.993651): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `ih_1` (calculated 3.42439): the printed height is that without distortion.
- **Doubtful values** `bf_2` (calculated 1.01955), `bf_3` (calculated 1.03921): one BF (0.98)
  printed for all positions; the table gives 0.99 to 1.04.
- **Doubtful value** `ih_2` (calculated 3.79855): printed image height 3.88 includes uncorrected
  barrel distortion; the traced real chief ray at the printed field angle gives 3.80.
