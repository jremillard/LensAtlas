# Zoom lens, 7 elements, 5.1 to 19.16 mm, f/3.51 to 6.96

- lens: US8587876B2/example-1
- source: US8587876B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 19.16
- f_number: 3.51 to 6.96
- half_field_deg: 39.38 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 5.1 to 19.16 mm at f/3.51 to 6.96, with a half field of 39.38 to 11.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.51 | 39.375 | 11.09 | 1.22 | 3.49 |
| 2 | 8.91 | 5.45 | 24.08 | 6.77 | 11.03 | 1.85 |
| 3 | 19.16 | 6.96 | 11.4 | 0.4 | 24.87 | 0.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.487 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 12.191 | 1.79 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 30.132 | 1.5 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -70 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.129 | 2.38 | 1.497 / 81.54 | element 3, asphere |
| 9 | -16.278 | 0.11 | air | asphere |
| 10 | 11.001 | 3.49 | 1.76182 / 26.52 | element 4 |
| 11 | -12.852 | 0.4 | 1.84666 / 23.78 | element 5 |
| 12 | 4.54 | d12 | air |  |
| 13 | 14.287 | 2.9 | 1.5311 / 55.91 | element 6 |
| 14 | -9.746 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.08019E-03 | -3.26772E-05 | 3.75554E-07 |
| 2 | 3.328 | 6.5891E-04 | 1.8888E-05 | -7.45717E-07 |
| 5 | 0 | -6.95567E-04 | 3.7413E-05 | 1.19289E-07 |
| 6 | 0 | -5.64334E-04 | 2.76133E-05 | 3.58379E-07 |
| 8 | 0 | -3.97291E-04 | 9.65125E-07 | 0 |
| 9 | 0 | 4.5818E-04 | 0 | 0 |
| 14 | 0 | 4.52981E-04 | 2.255E-09 | 0 |
| 15 | 0 | -9.1914E-04 | 1.88942E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.375 deg, position 1 | 3.74 | mm | 0.0748 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.91 | mm | 0.0356 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.08 deg, position 2 | 4.04 | mm | 0.0808 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.16 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.4 deg, position 3 | 4.04 | mm | 0.0808 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
