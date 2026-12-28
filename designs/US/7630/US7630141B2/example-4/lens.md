# Zoom lens, 16 elements, 7.44 to 90.17 mm, f/2.5 to 3.6

- lens: US7630141B2/example-4
- source: US7630141B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.44 to 90.17
- f_number: 2.5 to 3.6
- half_field_deg: 36.5 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 16 elements and 2 aspheric surfaces. The focal length is 7.44 to 90.17 mm at
f/2.5 to 3.6, with a half field of 36.5 to 3.5 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.44 | 2.5 | 36.5 | 1 | 40.33 | 1.29 | 14.22 | 3.7 | 5.579889 |
| 2 | 25.87 | 3.1 | 12 | 39.98 | 9.34 | 14.03 | 10.17 | 6.96 | 5.578856 |
| 3 | 90.17 | 3.6 | 3.5 | 85.65 | 1.8 | 22.87 | 11.35 | 2.68 | 5.588413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.3681 | 3 | 1.84666 / 23.9 | element 1 |
| 2 | 76.878 | 7.5 | 1.583126 / 59.4 | element 2 |
| 3 | 3331.9206 | 0.2 | air |  |
| 4 | 74.1874 | 4.5 | 1.696797 / 55.5 | element 3 |
| 5 | 138.349 | d5 | air |  |
| 6 | 52.4076 | 1.5 | 1.834807 / 42.7 | element 4 |
| 7 | 13.9045 | 7.8 | air |  |
| 8 | -96.1039 | 1.1 | 1.772499 / 49.6 | element 5 |
| 9 | 43.8328 | 0.7 | air |  |
| 10 | 23.0329 | 4.4 | 1.84666 / 23.9 | element 6 |
| 11 | -166.9463 | 1.1 | 1.834807 / 42.7 | element 7 |
| 12 | 40.9356 | d12 | air |  |
| 13 | infinity | 2.85 | air | stop |
| 14 | 55.4646 | 2.6 | 1.696797 / 55.5 | element 8 |
| 15 | -37.4229 | 0.5 | air |  |
| 16 | 143.4269 | 3.4 | 1.603112 / 60.6 | element 9 |
| 17 | -18.5766 | 0.8 | 1.84666 / 23.9 | element 10 |
| 18 | -52.0513 | d18 | air |  |
| 19 | -16.4692 | 2.5 | 1.688931 / 31.1 | element 11, asphere |
| 20 | -12.379 | 1 | 1.51633 / 64.1 | element 12 |
| 21 | 202.3067 | d21 | air |  |
| 22 | 19.1851 | 5 | 1.696797 / 55.5 | element 13 |
| 23 | -43.2878 | 0.2 | air |  |
| 24 | 15.6598 | 5 | 1.496999 / 81.5 | element 14 |
| 25 | -19.3663 | 0.8 | 1.8061 / 33.3 | element 15 |
| 26 | 18.48 | 1.3 | air |  |
| 27 | -180.4304 | 2.4 | 1.583126 / 59.4 | element 16 |
| 28 | -51.6191 | d28 | air | asphere |
| 29 | infinity | 3.5 | 1.51633 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.148433 | 1.54153E-05 | 3.68917E-07 | -7.67521E-09 |
| 28 | -78.4496 | 5.99482E-05 | 5.10736E-07 | -1.13419E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.44 | mm | 0.0298 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.59 | mm | 0.0464 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.5 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 25.87 | mm | 0.103 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.85 | mm | 0.0594 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.0 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 90.17 | mm | 0.361 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.57 | mm | 0.0451 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful values** `ih_1` (calculated 5.29088), `ih_2` (calculated 5.71063), `ih_3` (calculated
  5.64763): the printed height is that without distortion.
