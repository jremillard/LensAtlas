# Zoom lens, 6 elements, 4.7 to 22.2 mm, f/3.5 to 6

- lens: US8498057B2/embodiment-8
- source: US8498057B2
- example: Numerical Embodiment 8, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.2
- f_number: 3.5 to 6
- half_field_deg: 42.5 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.7 to 22.2 mm at f/3.5 to 6, with a
half field of 42.5 to 10.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.5 | 42.5 | 16.691 | 2.858 | 3.789 | 0.590606 |
| 2 | 10 | 5.3 | 22.5 | 6.169 | 10.255 | 2.776 | 0.590532 |
| 3 | 22.2 | 6 | 10.4 | 0.55 | 23.671 | 1.8 | 0.590291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.193 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 6.806 | 1.92 | air |  |
| 3 | 15.85 | 1.93 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 134.772 | d4 | air | asphere |
| 5 | infinity | 0.65 | air | stop |
| 6 | 6.547 | 2.28 | 1.883 / 40.8 | element 3 |
| 7 | -23.983 | 0.74 | 1.94594 / 18 | element 4 |
| 8 | 43.225 | 0.696 | air |  |
| 9 | 7.698 | 1 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 4.633 | d10 | air | asphere |
| 11 | 47.365 | 1.83 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -12.336 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.56 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.469E-05 | 8.968E-07 | 2.215E-07 | -5.423E-09 |
| 4 | 0 | -3.177E-04 | -4.275E-06 | 3.587E-07 | -1.09E-08 |
| 9 | 3.247 | -1.384E-03 | -1.091E-04 | 3.803E-07 | -5.841E-07 |
| 10 | -0.04 | 1.035E-03 | 1.902E-05 | -6.432E-06 | 2.487E-07 |
| 11 | 0 | 5.933E-04 | -3.927E-05 | 3.051E-06 | -7.615E-08 |
| 12 | 0 | 1.087E-03 | -6.513E-05 | 4.372E-06 | -1.043E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.5 deg, position 2 | 4.08 | mm | 0.0816 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0111 | printed | TABLE-US-00029 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.4 deg, position 3 | 4.08 | mm | 0.0816 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
