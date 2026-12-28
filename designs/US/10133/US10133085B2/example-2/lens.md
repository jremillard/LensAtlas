# Zoom lens, 20 elements, 12.371 to 98.421 mm, f/4.08

- lens: US10133085B2/example-2
- source: US10133085B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.371 to 98.421
- f_number: 4.08
- half_field_deg: 41.5 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens with blur correction and image pickup
apparatus using the same". It has 20 elements and 5 aspheric surfaces. The focal length is 12.371 to
98.421 mm at f/4.08, with a half field of 41.5 to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.371 | 4.08 | 41.5 | 0.6 | 30.615 | 1.732 | 2.573 | 14.676022 |
| 2 | 34.618 | 4.082 | 16.9 | 24.757 | 9.961 | 11.18 | 5.919 | 14.677688 |
| 3 | 98.421 | 4.077 | 6.05 | 54.714 | 1.43 | 20.258 | 10.376 | 14.683348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.604 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 62.092 | 8.144 | 1.497 / 81.54 | element 2 |
| 3 | 701.981 | 0.15 | air |  |
| 4 | 55.484 | 5.211 | 1.497 / 81.54 | element 3 |
| 5 | 113.234 | d5 | air |  |
| 6 | 135.727 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 14.056 | 6.845 | air | asphere |
| 8 | -22.42 | 1 | 1.6968 / 55.53 | element 5 |
| 9 | 19.21 | 5.822 | 2.001 / 29.13 | element 6 |
| 10 | -27.768 | 0.729 | air |  |
| 11 | -19.052 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -136.592 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 27.524 | 2.702 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -157.735 | 2.481 | air | asphere |
| 16 | 1402.695 | 3.837 | 1.497 / 81.54 | element 9 |
| 17 | -23.561 | 0.2 | air |  |
| 18 | 728.744 | 1 | 1.74077 / 27.79 | element 10 |
| 19 | 23.023 | 6.953 | 1.497 / 81.54 | element 11 |
| 20 | -22.28 | d20 | air |  |
| 21 | 238.879 | 0.9 | 1.8061 / 40.92 | element 12, asphere |
| 22 | 12.341 | 2.157 | 1.8081 / 22.76 | element 13 |
| 23 | 21.212 | d23 | air |  |
| 24 | 39.813 | 3.913 | 1.497 / 81.54 | element 14 |
| 25 | -34.521 | 1.293 | air |  |
| 26 | -100.711 | 2.029 | 1.8081 / 22.76 | element 15 |
| 27 | -33.629 | 0.9 | 1.59282 / 68.62 | element 16 |
| 28 | 35.675 | 1.833 | air |  |
| 29 | -121.577 | 0.9 | 1.7725 / 49.6 | element 17 |
| 30 | 36.543 | 1.417 | air |  |
| 31 | 30.913 | 4.964 | 1.497 / 81.54 | element 18 |
| 32 | -48.312 | 0.2 | air |  |
| 33 | 37.497 | 1.3 | 1.92119 / 23.96 | element 19 |
| 34 | 19.614 | 6.886 | 1.48749 / 70.23 | element 20 |
| 35 | -53.176 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.2988E-05 | 1.2693E-07 | -1.0541E-09 | 2.7053E-12 |
| 7 | 0 | 1.9823E-06 | 1.4018E-07 | 2.0016E-09 | -2.1018E-11 |
| 14 | 0 | 2.6492E-05 | 1.205E-07 | 1.0185E-09 | -4.2548E-13 |
| 15 | 0 | 8.7485E-05 | 1.8179E-07 | 8.6259E-10 | 0 |
| 21 | 0 | -6.5574E-06 | 2.1171E-08 | 2.1192E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.371 | mm | 0.0495 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.673 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.5 deg, position 1 | 9.73 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.618 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.673 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 98.421 | mm | 0.394 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.673 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
