# Zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.99 to 6

- lens: US7646547B2/example-10
- source: US7646547B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.6
- f_number: 3.99 to 6
- half_field_deg: 34.05 to 10.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.8 to
19.6 mm at f/3.99 to 6, with a half field of 34.05 to 10.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.8 | 3.99 | 34.045 | 14.68 | 7.03 | 2.83 |
| 2 | 13.73 | 5.14 | 14.93 | 4.75 | 11.66 | 2.66 |
| 3 | 19.6 | 6 | 10.395 | 1.59 | 17.17 | 1.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.658 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 10.548 | 1.15 | 1.84666 / 23.78 | element 2 |
| 3 | 11.669 | d3 | air | asphere |
| 4 | infinity | -0.04 | air | stop |
| 5 | 16.216 | 1.6 | 1.72916 / 54.68 | element 3, asphere |
| 6 | -20 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | -4.309 | 0.1 | air | asphere |
| 8 | -8.799 | 1.75 | 1.83481 / 42.71 | element 5 |
| 9 | -9.613 | 0.5 | 1.76182 / 26.52 | element 6 |
| 10 | -24.033 | d10 | air |  |
| 11 | -63.929 | 1.9 | 1.8061 / 40.92 | element 7 |
| 12 | 46.967 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.23221E-04 | -3.54661E-06 | 1.03494E-07 | -9.58241E-10 |
| 3 | 0 | -5.10764E-05 | 0 | 0 | 0 |
| 5 | 0 | -2.10331E-03 | -1.14105E-04 | -1.82025E-05 | -2.69682E-06 |
| 7 | 0 | -6.08013E-04 | -2.86534E-05 | -2.29854E-05 | 4.90151E-07 |
| 12 | 0 | 1.20316E-03 | 7.08569E-06 | -3.62446E-06 | 2.66828E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.32 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.045 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 13.73 | mm | 0.0549 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.15 | mm | 0.0166 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.67 | mm | 0.0107 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 2.65152): printed BF is the sum of the printed spacings
  (plates t/n); paraxial focus differs slightly.
