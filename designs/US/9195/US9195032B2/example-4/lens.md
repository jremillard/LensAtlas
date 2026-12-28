# Zoom lens, 9 elements, 4.69 to 18.02 mm, f/2.04 to 4.77

- lens: US9195032B2/example-4
- source: US9195032B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 18.02
- f_number: 2.04 to 4.77
- half_field_deg: 41.56 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 9 elements and 7 aspheric surfaces. The focal length is 4.69 to
18.02 mm at f/2.04 to 4.77, with a half field of 41.56 to 12.45 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.04 | 41.56 | 18.14 | 4.15 | 2.83 | 1.81 |
| 2 | 9.11 | 3.22 | 23.965 | 9.98 | 2.59 | 13.28 | 1.07 |
| 3 | 18.02 | 4.77 | 12.45 | 1.1 | 4.42 | 20.91 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.843 | 0.7 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 7.644 | 2.33 | air | asphere |
| 3 | infinity | 9.9 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 24.51 | 1.4 | 1.92286 / 18.9 | element 2 |
| 6 | 51.949 | d6 | air |  |
| 7 | infinity | 1.1 | air | stop |
| 8 | 8.754 | 2.45 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -28.998 | 0.2 | air | asphere |
| 10 | 9.476 | 1.52 | 1.51633 / 64.14 | element 4 |
| 11 | 11.791 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | 6.561 | 1.24 | air |  |
| 13 | 55.251 | 0.5 | 1.69895 / 30.13 | element 6 |
| 14 | 13.166 | 1.72 | 1.58313 / 59.38 | element 7 |
| 15 | -15.732 | d15 | air | asphere |
| 16 | 27.444 | 0.5 | 1.51633 / 64.14 | element 8 |
| 17 | 6.814 | d17 | air | asphere |
| 18 | 25.778 | 2.49 | 1.58313 / 59.38 | element 9 |
| 19 | -9.413 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.91111E-05 | 9.83567E-08 | -8.64103E-10 | -3.48452E-12 |
| 2 | -0.58 | -2.1666E-04 | -1.3994E-07 | -4.79094E-09 | 0 |
| 8 | -0.463 | -5.44461E-05 | 2.29575E-07 | 4.47084E-10 | 0 |
| 9 | 0 | 2.24075E-04 | -1.40874E-06 | 8.48251E-09 | 0 |
| 15 | 0 | 4.61499E-06 | -5.50121E-08 | 5.82837E-09 | 0 |
| 17 | 0 | -1.13376E-04 | 4.51512E-07 | 3.26203E-08 | 0 |
| 19 | 0 | 1.65047E-03 | -4.18933E-05 | 5.27429E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.16 | mm | 0.0126 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.56 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.11 | mm | 0.0364 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.39 | mm | 0.00956 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.965 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.02 | mm | 0.0721 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.83 | mm | 0.00901 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.45 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_2` (calculated 2.40101): printed BF does not follow exactly from the
  2-decimal table spaces (paraxial focus differs by 0.01-0.05).
