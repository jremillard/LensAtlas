# Zoom lens, 11 elements, 9.52 to 24.84 mm, f/1.86 to 2.93

- lens: US11789246B2/table-16
- source: US11789246B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.52 to 24.84
- f_number: 1.86 to 2.93
- half_field_deg: 49.79 to 23.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 8 aspheric surfaces. The focal length is 9.52
to 24.84 mm at f/1.86 to 2.93, with a half field of 49.79 to 23.51 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.52 | 1.86 | 49.79 | 33.62 | 6.919 | 3.249 | 6.304 | 6.527 | 2.202949 |
| 2 | 15.38 | 2.37 | 36.67 | 18.45 | 0.973 | 7.179 | 9.826 | 6.537 | 2.203132 |
| 3 | 24.84 | 2.93 | 23.51 | 4.711 | 1.391 | 13.024 | 14.981 | 6.87 | 2.20078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.25 | 1.932 | 1.6935 / 53.2 | element 1 |
| 2 | 13.23 | 12.658 | air | asphere |
| 3 | -50.417 | 1.38 | 1.5891 / 61.1 | element 2 |
| 4 | 71.694 | 0.483 | air | asphere |
| 5 | 36.339 | 3.45 | 2.0007 / 25.5 | element 3 |
| 6 | 118.316 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 19.982 | 4.278 | 1.7433 / 49.3 | element 4, asphere |
| 9 | 304.357 | 2.484 | air | asphere |
| 10 | 24.138 | 3.312 | 1.5932 / 67.9 | element 5 |
| 11 | 301.893 | 0.69 | 1.738 / 32.3 | element 6 |
| 12 | 14.52 | 3.45 | air |  |
| 13 | 21.813 | 1.242 | 1.7283 / 28.4 | element 7 |
| 14 | 15.913 | 4.83 | 1.4971 / 81.5 | element 8 |
| 15 | -28.043 | d15 | air | asphere |
| 16 | -439.009 | 1.104 | 1.7433 / 49.3 | element 9, asphere |
| 17 | 41.31 | d17 | air | asphere |
| 18 | 39.581 | 4.416 | 1.6226 / 58.2 | element 10, asphere |
| 19 | -68.087 | d19 | air |  |
| 20 | -175.4305 | 1.811 | 1.7725 / 49.6 | element 11 |
| 21 | -498.7061 | 0.84622 | air |  |
| 22 | infinity | 1.55 | 1.5168 / 63.8 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.051 | 7.417E-05 | -1.332E-07 | 4.21E-10 | -6.374E-13 |
| 4 | 0 | 9.044E-06 | 4.587E-09 | 2.992E-11 | 1.515E-14 |
| 8 | -0.313 | -4.417E-07 | 1.966E-08 | 0 | 0 |
| 9 | 0 | 1.278E-05 | 8.994E-09 | 0 | 0 |
| 15 | 0 | 1.187E-05 | 5.679E-08 | -9.484E-10 | 5.882E-12 |
| 16 | 0 | 3.405E-05 | 3.755E-08 | 0 | 0 |
| 17 | 0 | 5.05E-05 | 3.429E-08 | 3.867E-10 | -2.196E-12 |
| 18 | 0 | -5.487E-06 | 1.209E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.52 | mm | 0.0381 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 15.38 | mm | 0.0615 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 24.84 | mm | 0.0994 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
