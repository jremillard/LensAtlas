# Zoom lens, 11 elements, 5.3507 to 24.8617 mm, f/1.97246 to 3.35695

- lens: US8379317B2/embodiment-3
- source: US8379317B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3507 to 24.8617
- f_number: 1.97246 to 3.35695
- half_field_deg: 36.8515 to 8.9346
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.3507 to 24.8617 mm at f/1.97246 to
3.35695, with a half field of 36.8515 to 8.9346 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3507 | 1.97246 | 36.8515 | 0.3508 | 22.3793 | 2.6591 | 6.463904 |
| 2 | 8.5305 | 2.24636 | 25.4297 | 3.6006 | 12.4426 | 3.8513 | 7.555612 |
| 3 | 24.8617 | 3.35695 | 8.9346 | 11.2367 | 0.5008 | 13.4013 | 8.504179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.965 | 3.333 | 1.65368 / 59.1 | element 1 |
| 2 | 179.712 | d2 | air |  |
| 3 | -1718.228 | 0.4 | 1.67154 / 57.3 | element 2 |
| 4 | 7.658 | 3.392 | air |  |
| 5 | 80.385 | 0.5 | 1.69384 / 53.1 | element 3, asphere |
| 6 | 11.183 | 1.65 | air | asphere |
| 7 | 14.838 | 1.322 | 1.93902 / 25 | element 4 |
| 8 | 39.231 | d8 | air |  |
| 9 | 7.585 | 2.253 | 1.85318 / 30.2 | element 5 |
| 10 | 65.228 | 0.157 | air |  |
| 11 | 8.678 | 1.779 | 1.772 / 50 | element 6, asphere |
| 12 | -25.949 | 0.008 | 1.56732 / 42.8 | element 7 |
| 13 | -25.949 | 0.3 | 1.92639 / 20.8 | element 8 |
| 14 | 5.196 | 1.635 | air |  |
| 15 | infinity | 1.473 | air | stop |
| 16 | -11.242 | 0.4 | 1.50379 / 67.4 | element 9, asphere |
| 17 | -20.455 | 0.1 | air | asphere |
| 18 | 30.807 | 1.272 | 1.487 / 82 | element 10 |
| 19 | -13.25 | d19 | air |  |
| 20 | 16.608 | 1.114 | 1.82613 / 23.9 | element 11 |
| 21 | 111.902 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.35325E-04 | 9.2189E-07 | 5.32851E-08 | -7.43092E-10 |
| 6 | 0 | -2.57646E-04 | -1.83474E-06 | 1.26617E-07 | -2.03744E-09 |
| 11 | 0 | -2.96873E-04 | 1.43464E-07 | -1.07913E-06 | 4.06193E-08 |
| 16 | 0 | 2.2139E-05 | -9.44767E-06 | 0 | 0 |
| 17 | 0 | 7.98058E-05 | -6.02891E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3507 | mm | 0.0214 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.46405 | mm | 0.0259 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.8516 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.5305 | mm | 0.0341 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.55581 | mm | 0.0302 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 24.8617 | mm | 0.0994 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.50477 | mm | 0.034 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
