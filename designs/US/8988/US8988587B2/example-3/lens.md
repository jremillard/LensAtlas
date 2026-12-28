# Zoom lens, 9 elements, 2.24 to 9.1 mm, f/1.24 to 2.39

- lens: US8988587B2/example-3
- source: US8988587B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.24 to 9.1
- f_number: 1.24 to 2.39
- half_field_deg: 80.71 to 18.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.24 to 9.1 mm at f/1.24
to 2.39, with a half field of 80.71 to 18.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.24 | 1.24 | 80.71 | 29.29 | 10.86 | 1.48 | 1.48 |
| 2 | 3.12 | 1.39 | 55.78 | 17.15 | 9.6 | 1.46 | 2.77 |
| 3 | 9.1 | 2.39 | 18.81 | 3.06 | 1.19 | 1.67 | 10.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.937 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 15.652 | 2.78 | air |  |
| 3 | 28.796 | 0.95 | 1.883 / 40.8 | element 2 |
| 4 | 10.322 | 5.71 | air |  |
| 5 | -92.802 | 0.75 | 1.834 / 37.2 | element 3 |
| 6 | 13.8 | 1.78 | air |  |
| 7 | 17.4 | 2.88 | 1.95906 / 17.5 | element 4 |
| 8 | 65.595 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 18.429 | 2 | 1.75501 / 51.2 | element 5, asphere |
| 11 | 124.765 | 0.23 | air | asphere |
| 12 | 12.57 | 3.54 | 1.62041 / 60.3 | element 6 |
| 13 | -31.579 | d13 | air |  |
| 14 | 15.719 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 7.079 | 1.55 | air |  |
| 16 | 20.305 | 1.79 | 1.53172 / 48.8 | element 8 |
| 17 | -18.342 | d17 | air |  |
| 18 | -23.997 | 0.69 | 1.83481 / 42.7 | element 9 |
| 19 | -20.073 | 1.17 | air |  |
| 20 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 10 | -9.72367 | -1.33721E-05 | -9.33531E-07 | 6.6026E-09 |
| 11 | -808.126 | -1.25998E-05 | -6.93092E-07 | 6.74575E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.24 | mm | 0.00896 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.31 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 3.12 | mm | 0.0125 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.31 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 9.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.31 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
