# Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63

- lens: US8405914B2/example-6
- source: US8405914B2
- example: Example 6, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 19.57
- f_number: 4.04 to 5.63
- half_field_deg: 30.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 8 aspheric surfaces. The focal length is 6.87 to 19.57 mm at f/4.04 to 5.63,
with a half field of 30.6 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.87 | 4.04 | 30.6 | 0.45 | 5.913 | 5.232 | 3.01 | 3.314 | 0.580131 |
| 2 | 11.5 | 4.77 | 19.4 | 2.962 | 3.401 | 2.918 | 3.051 | 5.587 | 0.562112 |
| 3 | 19.57 | 5.63 | 11.7 | 5.17 | 1.193 | 0.5 | 3 | 8.056 | 0.574707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.544 | 0.6 | 1.9211 / 22.4 | element 1 |
| 2 | 29.995 | 0.69 | air |  |
| 3 | infinity | 7.24 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.82 | 2.32 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -19.944 | d6 | air | asphere |
| 7 | -41.166 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 7.616 | 1.3 | air |  |
| 9 | -12.754 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 8.089 | 1.27 | 1.9211 / 22.4 | element 5 |
| 11 | -180.221 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 10.571 | 0.93 | 1.80892 / 40.5 | element 6, asphere |
| 14 | 28.627 | d14 | air |  |
| 15 | 7.369 | 1.24 | 1.58313 / 59.4 | element 7, asphere |
| 16 | -244.489 | 0.87 | air |  |
| 17 | 12.582 | 0.5 | 1.90366 / 31.3 | element 8 |
| 18 | 4.284 | 1.85 | 1.497 / 81.6 | element 9 |
| 19 | -21.061 | d19 | air |  |
| 20 | 5.218 | 0.89 | 1.607 / 27 | element 10, asphere |
| 21 | 3.556 | d21 | air | asphere |
| 22 | 11.492 | 1.83 | 1.53048 / 55.7 | element 11, asphere |
| 23 | 13.377 | 2.47 | air | asphere |
| 24 | infinity | 0.78 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.06012E-04 | -5.40796E-06 | 7.12809E-07 | -3.23538E-08 | 5.97394E-10 |
| 6 | 0 | 2.74851E-05 | -5.8821E-06 | 9.66924E-07 | -4.98151E-08 | 9.83116E-10 |
| 13 | 0 | -1.28727E-04 | -5.95887E-06 | 1.12441E-06 | -1.28753E-07 | 0 |
| 15 | 0 | -3.18593E-04 | 9.83999E-06 | -1.438E-06 | 1.37381E-07 | 0 |
| 20 | 0 | 3.2651E-04 | 6.85861E-06 | -1.64181E-05 | 1.89533E-06 | 0 |
| 21 | 0 | -2.4699E-04 | 1.19056E-06 | -4.31224E-05 | 3.70871E-06 | 0 |
| 22 | 0 | -3.52353E-03 | 3.39536E-04 | -3.09308E-05 | 1.6631E-06 | -3.65145E-08 |
| 23 | 0 | -6.55134E-03 | 5.13038E-04 | -3.99815E-05 | 1.91978E-06 | -3.80232E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.58 | mm | 0.0143 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.6 deg, position 1 | 3.42 | mm | 0.0684 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.58 | mm | 0.0143 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 19.57 | mm | 0.0783 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.58 | mm | 0.0143 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 3.56453), `bf_2` (calculated 3.54651), `bf_3` (calculated
  3.55911): paraxial focus of the printed spaces is 3.55 to 3.56 against printed BF 3.58.
