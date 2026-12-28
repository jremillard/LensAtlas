# Zoom lens, 8 elements, 2.42 to 9.6 mm, f/1.24 to 2.34

- lens: US8988587B2/example-1
- source: US8988587B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.42 to 9.6
- f_number: 1.24 to 2.34
- half_field_deg: 78.64 to 17.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.42 to 9.6 mm at f/1.24
to 2.34, with a half field of 78.64 to 17.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d7 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 2.42 | 1.24 | 78.64 | 26.78 | 10.66 | 1.01 | 1.5 |
| 2 | 3.28 | 1.36 | 54.23 | 16.25 | 9.52 | 1.01 | 2.64 |
| 3 | 9.6 | 2.34 | 17.85 | 3.06 | 1.17 | 0.97 | 11.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.22 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 11.602 | 7.26 | air |  |
| 3 | -194.256 | 0.75 | 1.804 / 46.6 | element 2 |
| 4 | 11.451 | 2.89 | air |  |
| 5 | 15.219 | 2.09 | 2.10205 / 16.8 | element 3 |
| 6 | 23.855 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 15.43 | 1.8 | 1.72903 / 54 | element 4, asphere |
| 9 | 42.433 | 0.23 | air | asphere |
| 10 | 12.499 | 3.18 | 1.788 / 47.4 | element 5 |
| 11 | -62.547 | d11 | air |  |
| 12 | 14.356 | 0.7 | 2.10205 / 16.8 | element 6 |
| 13 | 7.168 | 1.27 | air |  |
| 14 | 37.943 | 1.54 | 1.66672 / 48.3 | element 7 |
| 15 | -17.888 | d15 | air |  |
| 16 | -105.464 | 0.83 | 1.51633 / 64.1 | element 8 |
| 17 | -37.259 | 1.55 | air |  |
| 18 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 19 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 8 | -4.86347 | -3.83751E-05 | -8.23925E-07 | 0 |
| 9 | 0 | -3.5895E-05 | -7.62751E-07 | 6.23432E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.42 | mm | 0.00968 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 3.28 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
