# Zoom lens, 9 elements, 2.23 to 11.75 mm, f/1.44 to 2.41

- lens: US10908400B2/example-3
- source: US10908400B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.23 to 11.75
- f_number: 1.44 to 2.41
- half_field_deg: 40.5 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.23 to 11.75 mm at f/1.44 to 2.41, with a half field of 40.5 to 7.5 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.23 | 1.44 | 40.5 | 0.83 | 11.25 | 4.81 | 1.75 |
| 2 | 6.77 | 1.93 | 12.8 | 8.85 | 3.22 | 3.04 | 3.52 |
| 3 | 11.75 | 2.41 | 7.5 | 10.83 | 1.25 | 1.27 | 5.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.812 | 3.73 | 1.804 / 46.6 | element 1 |
| 2 | -80.555 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | 229.704 | d3 | air |  |
| 4 | 312.257 | 0.4 | 2.001 / 29.1 | element 3 |
| 5 | 4.518 | 2.38 | air |  |
| 6 | -8.438 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 72.812 | 0.41 | air |  |
| 8 | 23.29 | 1.37 | 1.95906 / 17.5 | element 5 |
| 9 | -15.438 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 4.313 | 2.5 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -15.592 | 0.15 | air | asphere |
| 13 | 5.073 | 1.51 | 1.48749 / 70.2 | element 7 |
| 14 | 29.323 | 0.35 | 2.00069 / 25.5 | element 8 |
| 15 | 3.164 | 0.37 | air |  |
| 16 | 5.801 | 1.25 | 1.60311 / 60.6 | element 9 |
| 17 | -16.218 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.24402E-03 | -4.03182E-05 | 8.84866E-07 | -1.32893E-07 | -4.32778E-09 |
| 12 | 0 | 8.10344E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.23 | mm | 0.00892 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.28 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 6.77 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.05 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 11.75 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.82 | mm | 0.0313 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
