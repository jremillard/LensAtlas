# Zoom lens, 9 elements, 5.13 to 39.5 mm, f/3.41 to 7.05

- lens: US8159758B2/embodiment-4
- source: US8159758B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 39.5
- f_number: 3.41 to 7.05
- half_field_deg: 34.2 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having same". It has 9 elements and 3 aspheric surfaces. The focal length is 5.13 to 39.5 mm at
f/3.41 to 7.05, with a half field of 34.2 to 5.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.41 | 34.2 | 0.48 | 18.09 | 5.44 | 3.77 |
| 2 | 18.02 | 4.77 | 12.1 | 10.07 | 3.28 | 6.18 | 9.27 |
| 3 | 39.5 | 7.05 | 5.6 | 15.95 | 1.15 | 20.96 | 4.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.962 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 15.006 | 2.7 | 1.59201 / 67 | element 2 |
| 3 | 93.07 | d3 | air |  |
| 4 | -517.785 | 0.7 | 1.883 / 40.8 | element 3 |
| 5 | 6.397 | 2.72 | air |  |
| 6 | -142.266 | 0.55 | 1.76753 / 49.3 | element 4 |
| 7 | 25.79 | 0.3 | air | asphere |
| 8 | 13.077 | 1.3 | 1.94595 / 18 | element 5 |
| 9 | 40.611 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 7.83 | 1.6 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -16.38 | 0.2 | air | asphere |
| 13 | 3.789 | 1.3 | 1.60311 / 60.6 | element 7 |
| 14 | 6.413 | 0.5 | 2.00069 / 25.5 | element 8 |
| 15 | 3.19 | d15 | air |  |
| 16 | 14.551 | 1.7 | 1.6968 / 55.5 | element 9 |
| 17 | 127.295 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -7.49412 | -1.81694E-05 | -3.69008E-06 | 1.08496E-07 | -4.71719E-09 |
| 11 | -1.48671 | 5.14868E-05 | -7.59365E-06 | 0 | 0 |
| 12 | 8.75388 | 4.36212E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.02 | mm | 0.0721 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 39.5 | mm | 0.158 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.58 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
