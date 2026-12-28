# Zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.59 to 5.26

- lens: US8243183B2/example-2
- source: US8243183B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 23.87
- f_number: 3.59 to 5.26
- half_field_deg: 40.01 to 8.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 5.07 to 23.87 mm at f/3.59 to 5.26, with a half field
of 40.01 to 8.94 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.59 | 40.005 | 1.03 | 8.83 | 7.93 | 2.79 | 2.6 |
| 2 | 11.7 | 4.96 | 17.325 | 6.38 | 3.48 | 4.91 | 6.31 | 2.1 |
| 3 | 23.87 | 5.26 | 8.94 | 8.86 | 1 | 0.2 | 10.92 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.414 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 8.335 | 2.79 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.909 | 2.69 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -12.048 | d6 | air | asphere |
| 7 | -15.198 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 23.675 | 0.31 | air | asphere |
| 9 | -1230.529 | 1.38 | 1.92286 / 20.88 | element 4 |
| 10 | -10.449 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 65.116 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.235 | 3.1 | 1.51633 / 64.14 | element 6, asphere |
| 14 | -16.188 | 0.1 | air | asphere |
| 15 | 11.655 | 3.18 | 1.497 / 81.54 | element 7 |
| 16 | -7.238 | 0.5 | 1.58144 / 40.75 | element 8 |
| 17 | -16.61 | 0.1 | air |  |
| 18 | 15.002 | 2 | 1.76182 / 26.52 | element 9 |
| 19 | -7.169 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 4.4 | d20 | air |  |
| 21 | -88.231 | 1.75 | 1.51633 / 64.14 | element 11 |
| 22 | -9.746 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.598 | -9.55137E-05 | -8.44263E-07 | 2.97645E-08 | -9.71553E-10 |
| 6 | 0.306 | 9.36195E-05 | -7.48511E-07 | 5.34226E-08 | -1.13638E-09 |
| 7 | 5.341 | -4.72102E-04 | 4.10116E-05 | -5.18872E-07 | -2.95827E-08 |
| 8 | -81.332 | -7.36594E-05 | -3.65771E-06 | 2.00444E-06 | -1.22556E-07 |
| 13 | -0.648 | -4.89727E-05 | 5.25452E-06 | 4.40791E-07 | 0 |
| 14 | 0.366 | 4.80353E-04 | 7.90419E-07 | 6.83897E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.13 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.005 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.87 | mm | 0.0955 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 3.61509), `bf_3` (calculated 3.70257): printed BF is a
  nominal value (rounded d spaces); paraxial focus differs by a few hundredths.
