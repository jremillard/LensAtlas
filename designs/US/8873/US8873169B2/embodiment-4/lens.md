# Zoom lens, 9 elements, 5.12 to 49 mm, f/3.33 to 6.08

- lens: US8873169B2/embodiment-4
- source: US8873169B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 49
- f_number: 3.33 to 6.08
- half_field_deg: 37.81 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.12 to 49 mm at f/3.33 to
6.08, with a half field of 37.81 to 4.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.33 | 37.81 | 1.33 | 14.21 | 1 | 1 | 6.57 |
| 2 | 17.75 | 4.69 | 12.34 | 12.11 | 3.07 | 4.15 | 1.52 | 9.97 |
| 3 | 49 | 6.08 | 4.45 | 22.48 | 0.45 | 6.03 | 11.19 | 4.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.306 | 0.8 | 2.10205 / 16.8 | element 1 |
| 2 | 18.439 | 3.1 | 1.55332 / 71.7 | element 2 |
| 3 | -238.729 | d3 | air | asphere |
| 4 | -18.558 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.112 | 2.5 | air | asphere |
| 6 | 11.913 | 1 | 2.10205 / 16.8 | element 4 |
| 7 | 25.397 | d7 | air |  |
| 8 | 6.722 | 1.2 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -41.301 | 0.92 | air | asphere |
| 10 | infinity | 1.48 | air | stop |
| 11 | 11.609 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 6.246 | 0.46 | air |  |
| 13 | 87.268 | 1.2 | 1.60311 / 60.6 | element 7 |
| 14 | -9.505 | d14 | air |  |
| 15 | -44.923 | 0.5 | 1.883 / 40.8 | element 8 |
| 16 | 41.16 | d16 | air |  |
| 17 | 11.788 | 1.9 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -400.833 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1615.61 | -7.25163E-06 | 1.37358E-07 | -1.19462E-09 | 5.11325E-12 |
| 4 | -15.6497 | -1.85047E-04 | 1.26819E-05 | -4.33901E-07 | 6.21283E-09 |
| 5 | -0.862527 | -9.93858E-05 | 2.71283E-05 | -1.68074E-06 | 4.40656E-08 |
| 8 | -1.29443 | 1.30136E-04 | 2.48392E-05 | 2.20976E-06 | -3.98877E-07 |
| 9 | -297.32 | -2.7774E-04 | 7.79317E-05 | -3.65264E-06 | -9.96629E-08 |
| 17 | -0.343047 | -1.69549E-05 | 3.54151E-06 | -1.49724E-07 | 2.8678E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.81 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.75 | mm | 0.071 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.69 | mm | 0.0245 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
