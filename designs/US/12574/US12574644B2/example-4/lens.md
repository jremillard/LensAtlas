# Zoom lens, 16 elements, 21.88 to 67.57 mm, f/4.07 to 4.37

- lens: US12574644B2/example-4
- source: US12574644B2
- example: Example 4, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.88 to 67.57
- f_number: 4.07 to 4.37
- half_field_deg: 42.49 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 21.88 to 67.57 mm at f/4.07 to 4.37, with a
half field of 42.49 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d14 | d23 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.88 | 4.07 | 42.49 | 0.8 | 14.97 | 9.82 | 2.78 | 6.54 | 16.86 |
| 2 | 45.59 | 4.12 | 25.335 | 11.17 | 4.1 | 4.86 | 2.62 | 9.68 | 35.82 |
| 3 | 67.57 | 4.37 | 17.745 | 39.13 | 2.01 | 3.82 | 2.47 | 10.19 | 44.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.216 | 1 | 1.94595 / 18 | element 1 |
| 2 | 76.924 | 6.47 | 1.59282 / 68.6 | element 2 |
| 3 | 1882.947 | d3 | air |  |
| 4 | 63.113 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.995 | 9.21 | air |  |
| 6 | -109.042 | 1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 88.388 | 0.2 | air | asphere |
| 8 | 42.934 | 4.04 | 1.85478 / 24.8 | element 5 |
| 9 | -119.099 | 2.21 | air |  |
| 10 | -28.015 | 1.16 | 1.59282 / 68.6 | element 6 |
| 11 | -1439.537 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 32.879 | 3.3 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 80.385 | d14 | air | asphere |
| 15 | 20.962 | 0.92 | 1.95375 / 32.3 | element 8 |
| 16 | 15.551 | 6.2 | 1.497 / 81.6 | element 9 |
| 17 | -249.578 | 3 | air |  |
| 18 | -69.28 | 2.72 | 1.60342 / 38 | element 10 |
| 19 | -24.735 | 0 | air |  |
| 20 | -26.323 | 1 | 1.85451 / 25.2 | element 11 |
| 21 | -73.499 | 0.39 | air |  |
| 22 | 32.503 | 6.12 | 1.497 / 81.5 | element 12, asphere |
| 23 | -23.376 | d23 | air | asphere |
| 24 | -40.028 | 1.8 | 1.94595 / 18 | element 13 |
| 25 | -30.149 | 0.84 | air |  |
| 26 | -43.815 | 1 | 1.76802 / 49.2 | element 14, asphere |
| 27 | 52.784 | d27 | air | asphere |
| 28 | 63.808 | 1.66 | 1.59349 / 67 | element 15 |
| 29 | 122.711 | 6.25 | air |  |
| 30 | -19.51 | 1 | 1.8042 / 46.5 | element 16 |
| 31 | -27.201 | d31 | air |  |
| 32 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.30674E-08 | -1.15961E-07 | 3.21262E-10 | -1.65906E-12 | 5.49493E-15 |
| 7 | 0 | -1.02455E-05 | -1.65284E-07 | 8.17057E-10 | -6.46084E-12 | 2.70015E-14 |
| 13 | 0 | 2.02843E-06 | 6.29417E-08 | -4.21795E-10 | 3.55461E-12 | 0 |
| 14 | 0 | 1.06023E-05 | 9.96511E-08 | -6.33616E-10 | 4.95156E-12 | 0 |
| 22 | 0 | -1.77803E-05 | 6.36282E-09 | 1.01819E-10 | -1.94737E-12 | 1.03127E-14 |
| 23 | 0 | 2.92382E-05 | -4.05626E-11 | -7.36148E-11 | -1.25635E-12 | 8.53838E-15 |
| 26 | 0 | 1.45104E-05 | -4.43593E-08 | -2.87872E-10 | 0 | 0 |
| 27 | 0 | 1.29327E-05 | -3.3433E-08 | -2.02809E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.88 | mm | 0.0875 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.49 deg, position 1 | 20.04 | mm | 0.401 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 45.59 | mm | 0.182 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.335 deg, position 2 | 21.59 | mm | 0.432 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 67.57 | mm | 0.27 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.745 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.7485), `ih_3` (calculated 22.4395): the printed height
  is that without distortion.
